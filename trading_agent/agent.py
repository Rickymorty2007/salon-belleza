"""Orquestador del agente.

Uso:
    python -m trading_agent.agent run        # ciclo completo (vigilancia)
    python -m trading_agent.agent check      # diagnóstico de fuentes y broker
    python -m trading_agent.agent propose    # propuesta de la primera orden real

Cada ejecución:
  1. Conecta con el broker (o simulación) y reconcilia órdenes pendientes.
  2. Escanea todos los mercados y compara estrategias.
  3. Gestiona posiciones abiertas (stop, objetivo, señal de salida).
  4. Busca una entrada solo si supera todos los filtros de riesgo y costes.
  5. Registra decisiones, capital y errores; actualiza el panel y las alertas.
Siempre ejecuta en paralelo un libro SIMULADO (paper) para comparar.
"""
from __future__ import annotations

import argparse
import json
import logging
import sys
import traceback
from pathlib import Path

from . import dashboard
from .alerts import Alerts
from .broker_connector import BrokerError, PaperBroker, build_broker
from .config import PAPER_CAPITAL_EUR, UNIVERSE, Settings, capital_for
from .database import Database, now_iso
from .market_scanner import scan
from .portfolio_manager import PortfolioManager
from .risk_manager import RiskManager
from .trade_executor import TradeExecutor

log = logging.getLogger("agent")
INST = {i.symbol: i for i in UNIVERSE}


def _connect(settings: Settings, db: Database, alerts: Alerts):
    try:
        broker = build_broker(settings)
        info = broker.check_connection()
        db.set("connection", {**info, "checked_at": now_iso()})
        return broker, info
    except Exception as exc:  # noqa: BLE001
        msg = str(exc)
        db.set("connection", {"ok": False, "broker": settings.mode, "detail": msg[:200], "checked_at": now_iso()})
        db.log_error("broker_connector", msg)
        alerts.error("conexión con el broker", msg)
        return None, {"ok": False, "detail": msg}


def manage_book(mode: str, broker, scan_res: dict, settings: Settings, db: Database, alerts: Alerts,
                can_trade: bool, broker_free_cash: float | None) -> list[str]:
    is_real = mode == "live"
    pm = PortfolioManager(db, mode)
    rm = RiskManager(settings)
    ex = TradeExecutor(db, broker, pm, settings, alerts)
    notes = ex.reconcile() if can_trade else []
    rows = {r["symbol"]: r for r in scan_res["results"]}
    prices_eur = {s: r["price_eur"] for s, r in rows.items()}

    def decide(symbol, action, strategy, reason, details=None):
        db.log_decision(mode, is_real, symbol, action, strategy or "", reason, details)
        notes.append(f"[{mode}] {symbol}: {action} — {reason}")

    pending = ex.pending_orders()
    # --- 1. Posiciones abiertas ---------------------------------------------
    for p in pm.open_positions():
        row = rows.get(p["symbol"])
        if not row:
            decide(p["symbol"], "mantener", p["strategy"], "sin datos actualizados; no se actúa a ciegas")
            continue
        px_eur = row["price_eur"]
        atr_eur = row["atr"] * row["eur_rate"]
        new_stop = RiskManager.trail_stop(p, px_eur, atr_eur)
        if new_stop > p["stop_price"]:
            pm.update_stop(p["id"], new_stop)
            p["stop_price"] = new_stop
        sig = row["signals_by_strategy"].get(p["strategy"], 1)
        reason = RiskManager.exit_reason(p, px_eur, sig, atr_eur)
        if reason and can_trade and not pending:
            try:
                res = ex.sell(INST[p["symbol"]], p, row["price"], row["eur_rate"], reason)
                decide(p["symbol"], "vender", p["strategy"], reason, res)
            except Exception as exc:  # noqa: BLE001
                decide(p["symbol"], "error al vender", p["strategy"], str(exc))
        else:
            decide(p["symbol"], "mantener", p["strategy"],
                   f"precio {px_eur:.4f} €, stop {p['stop_price']:.4f} €, objetivo {p['take_profit']:.4f} €"
                   + (f" (salida pendiente: {reason})" if reason else ""))

    # --- 2. Nuevas entradas --------------------------------------------------
    open_pos = pm.open_positions()
    cash_ledger = pm.cash()
    cash, pos_val = pm.equity(prices_eur)
    equity = cash + pos_val
    available = cash_ledger if broker_free_cash is None else min(cash_ledger, broker_free_cash)
    if open_pos or ex.pending_orders():
        pass
    elif not scan_res["candidates"]:
        decide("—", "esperar", "", "ningún activo ejecutable tiene una estrategia validada con señal de compra")
    else:
        chosen = None
        for sym in scan_res["candidates"]:
            row, inst = rows[sym], INST[sym]
            plan = rm.plan_entry(inst, row["price"], row["eur_rate"], row["atr"], available, equity,
                                 len(open_pos), pm.trades_last_week(), pm.last_loss_at(),
                                 row["expected_edge_pct"], row["data_age_days"], capital_for(mode))
            if plan.ok:
                chosen = (row, inst, plan)
                break
            decide(sym, "descartar", row["best_strategy"], "; ".join(plan.reasons), plan.as_dict())
        if chosen:
            row, inst, plan = chosen
            if not can_trade:
                decide(inst.symbol, "propuesta (sin ejecutar)", row["best_strategy"],
                       "oportunidad válida pero falta autorización/conexión para operar", plan.as_dict())
                db.set(f"proposal:{mode}", {"symbol": inst.symbol, "name": inst.name, "row": row, "plan": plan.as_dict(),
                                            "ts": now_iso()})
            else:
                try:
                    res = ex.buy(inst, row, plan, row["best_strategy"])
                    decide(inst.symbol, "comprar", row["best_strategy"],
                           f"{plan.quantity:.6f} uds, límite {plan.limit_price:.4f}, desembolso máx. {plan.max_total_outlay_eur:.4f} €",
                           {**plan.as_dict(), **res})
                except Exception as exc:  # noqa: BLE001
                    decide(inst.symbol, "error al comprar", row["best_strategy"], str(exc))
        else:
            decide("—", "esperar", "", "las oportunidades no superan los filtros de riesgo/costes")

    cash, pos_val = pm.equity(prices_eur)
    db.log_equity(mode, is_real, cash, pos_val)
    return notes


def run(settings: Settings) -> int:
    db = Database(settings.db_path)
    alerts = Alerts(settings, db)
    run_id = db.execute("INSERT INTO runs(started_at,mode,status) VALUES(?,?,?)", (now_iso(), settings.mode, "running"))
    status, notes = "ok", []
    try:
        broker, info = (PaperBroker(), PaperBroker().check_connection()) if settings.mode == "paper" \
            else _connect(settings, db, alerts)
        if settings.mode == "paper":
            db.set("connection", {**info, "checked_at": now_iso()})
        scan_broker = broker or PaperBroker()
        scan_res = scan(scan_broker, settings, budget=1.0)
        db.execute("INSERT INTO scans(ts,payload) VALUES(?,?)", (scan_res["ts"], json.dumps(scan_res, default=str)))
        db.execute("DELETE FROM scans WHERE id NOT IN (SELECT id FROM scans ORDER BY id DESC LIMIT 3)")
        for e in scan_res["errors"]:
            db.log_error("market_data", e)
        if len(scan_res["errors"]) > len(UNIVERSE) // 2:
            alerts.error("fuentes de datos", f"{len(scan_res['errors'])} fuentes fallaron: " + "; ".join(scan_res["errors"][:5]))

        # Libro simulado siempre activo (10 € ficticios). Si cambia el capital
        # ficticio, se reinicia SOLO el historial simulado local.
        if db.get("paper_capital") != PAPER_CAPITAL_EUR:
            for t in ("positions", "equity", "orders", "decisions"):
                db.execute(f"DELETE FROM {t} WHERE mode='paper'")
            db.set("paper_capital", PAPER_CAPITAL_EUR)
        notes += manage_book("paper", PaperBroker(), scan_res, settings, db, alerts, True, None)

        if settings.mode in ("demo", "live") and broker is not None:
            can_trade = settings.mode == "demo" or settings.live_authorized
            free = info.get("free_cash")
            notes += manage_book(settings.mode, broker, scan_res, settings, db, alerts, can_trade,
                                 float(free) if free is not None else None)
            if settings.mode == "live" and not settings.live_authorized:
                prop = db.get("proposal:live")
                if prop:
                    alerts.send("Propuesta de primera orden REAL",
                                format_proposal(prop) + "\n\nNo se ejecutará sin tu autorización expresa.",
                                key="proposal")
    except Exception as exc:  # noqa: BLE001
        status = "error"
        db.log_error("agent", traceback.format_exc())
        alerts.error("agente", f"{type(exc).__name__}: {exc}")
    finally:
        db.execute("UPDATE runs SET finished_at=?, status=?, summary=? WHERE id=?",
                   (now_iso(), status, "\n".join(notes)[-4000:], run_id))
        db.execute("DELETE FROM runs WHERE id NOT IN (SELECT id FROM runs ORDER BY id DESC LIMIT 2000)")
        dashboard.write(db, settings.data_dir, settings.mode)
        db.close()
    print("\n".join(notes))
    return 0 if status == "ok" else 1


def format_proposal(prop: dict) -> str:
    p, r = prop["plan"], prop["row"]
    c = p["coste_compra"] or {}
    return (f"- Broker: Trading 212 (cuenta Invest)\n- Activo: {prop['name']} ({prop['symbol']}, ticker {r['broker_ticker']})\n"
            f"- Estrategia: {r['best_strategy']} (ventaja media histórica {r['expected_edge_pct']:.2f} % por operación)\n"
            f"- Cantidad: {p['quantity']:.6f} participaciones, orden límite a {p['limit_price']:.4f} {r['currency']}\n"
            f"- Importe estimado: {p['notional_eur']:.4f} €\n"
            f"- Costes de compra estimados: {c.get('total_eur', 0):.4f} € (comisión {c.get('comision_eur', 0)} €, "
            f"diferencial {c.get('diferencial_eur', 0)} €, divisa {c.get('cambio_divisa_eur', 0)} €, impuestos {c.get('impuestos_eur', 0)} €)\n"
            f"- Coste ida y vuelta estimado: {p['round_trip_cost_eur']:.4f} €\n"
            f"- DESEMBOLSO MÁXIMO: {p['max_total_outlay_eur']:.4f} € (dinero real: nunca más de 1 €)\n"
            f"- Stop-loss: {p['stop_price']:.4f} / Objetivo: {p['take_profit']:.4f} {r['currency']}")


def check(settings: Settings) -> int:
    """Diagnóstico de fuentes de datos, reglas reales de exchanges y broker."""
    from . import market_data as md
    report: dict = {"ts": now_iso(), "sources": {}, "kraken_rules": None, "broker": None}
    tests = {"yahoo:SXR8.DE": lambda: md.yahoo_daily("SXR8.DE"), "yahoo:AAPL": lambda: md.yahoo_daily("AAPL"),
             "yahoo:EURUSD=X": lambda: md.yahoo_daily("EURUSD=X"), "stooq:aapl.us": lambda: md.stooq_daily("AAPL"),
             "kraken:XBTEUR": lambda: md.kraken_daily("XBTEUR")}
    for name, fn in tests.items():
        try:
            df = fn()
            report["sources"][name] = {"ok": True, "rows": len(df), "last": str(df.index[-1].date()),
                                       "close": float(df["close"].iloc[-1])}
        except Exception as exc:  # noqa: BLE001
            report["sources"][name] = {"ok": False, "error": str(exc)[:200]}
    try:
        report["kraken_rules"] = md.kraken_pair_rules(["XBTEUR", "ETHEUR", "SOLEUR", "XRPEUR", "XDGEUR"])
    except Exception as exc:  # noqa: BLE001
        report["kraken_rules"] = {"error": str(exc)[:200]}
    if settings.mode != "paper":
        try:
            b = build_broker(settings)
            report["broker"] = b.check_connection()
            found = {i.symbol: b.resolve_ticker(i.isin, i.currency) for i in UNIVERSE if i.isin}
            report["broker"]["tickers"] = found
            sample = [x for x in b.instruments() if x.get("ticker") in found.values()]
            report["broker"]["instrument_meta"] = sample[:20]
        except (BrokerError, Exception) as exc:  # noqa: BLE001
            report["broker"] = {"ok": False, "error": str(exc)[:300]}
    else:
        report["broker"] = {"ok": None, "detail": "modo paper: sin credenciales de broker configuradas"}
    out = settings.data_dir / "diagnostico.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, default=str, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, default=str, ensure_ascii=False))
    return 0


def propose(settings: Settings) -> int:
    """Genera la propuesta de la primera orden real con datos actuales (sin ejecutar nada)."""
    db = Database(settings.db_path)
    rm = RiskManager(settings)
    broker = None
    if settings.t212_key:
        try:
            from .broker_connector import Trading212Broker
            broker = Trading212Broker(settings.t212_key, settings.t212_secret, "live", settings.data_dir / "cache")
        except Exception as exc:  # noqa: BLE001
            print("broker no disponible:", exc)
    res = scan(broker or PaperBroker(), settings, budget=1.0)
    lines = ["# Propuesta de primera orden real", "", f"Generada: {res['ts'][:16]} UTC", ""]
    chosen = None
    for sym in res["candidates"]:
        row = next(r for r in res["results"] if r["symbol"] == sym)
        plan = rm.plan_entry(INST[sym], row["price"], row["eur_rate"], row["atr"], 1.0, 1.0, 0, 0, None,
                             row["expected_edge_pct"], row["data_age_days"])
        if plan.ok:
            chosen = {"symbol": sym, "name": INST[sym].name, "row": row, "plan": plan.as_dict()}
            break
        lines.append(f"- {sym} descartado: {'; '.join(plan.reasons)}")
    if chosen:
        lines += ["", "## Orden propuesta", "", format_proposal(chosen)]
    else:
        lines += ["", "**Hoy no hay ninguna operación que supere los filtros. La decisión del agente es esperar.**"]
    lines += ["", "## Ranking de activos", "", "| Activo | Ejecutable | Mejor estrategia | Señal | Motivo |", "|---|---|---|---|---|"]
    for r in res["results"]:
        lines.append(f"| {r['symbol']} | {'sí' if r['executable'] else 'no'} | {r['best_strategy'] or '—'} "
                     f"| {r['signal_now']} | {r['feasibility']} |")
    if res["errors"]:
        lines += ["", "Errores: " + "; ".join(res["errors"])]
    out = settings.data_dir / "PROPUESTA_PRIMERA_ORDEN.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    db.close()
    print("\n".join(lines))
    return 0


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    ap = argparse.ArgumentParser(description="Agente autónomo de trading (capital 1 €)")
    ap.add_argument("command", choices=["run", "check", "propose"])
    ap.add_argument("--mode", choices=["paper", "demo", "live"])
    ap.add_argument("--state-dir")
    a = ap.parse_args(argv)
    s = Settings()
    if a.mode:
        s.mode = a.mode
    if a.state_dir:
        s.data_dir = Path(a.state_dir)
    if s.mode not in ("paper", "demo", "live"):
        print("TRADING_MODE inválido", file=sys.stderr)
        return 2
    return {"run": run, "check": check, "propose": propose}[a.command](s)


if __name__ == "__main__":
    sys.exit(main())
