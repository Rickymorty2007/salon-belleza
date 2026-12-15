"""Escáner multimercado: acciones, ETF, cripto, divisas y materias primas.

Para cada activo: descarga datos, calcula indicadores, compara estrategias,
estima costes y comprueba si es EJECUTABLE con el capital y broker reales.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone

from . import market_data as md
from . import strategy_engine as se
from . import research_lab
from . import technical_analysis as ta
from .config import UNIVERSE, Instrument, Settings
from .risk_manager import round_trip_pct

log = logging.getLogger(__name__)


def _feasibility(inst: Instrument, broker, kraken_rules: dict, price_eur: float, budget: float,
                 settings: Settings) -> tuple[bool, str, str | None]:
    """Devuelve (ejecutable, motivo, ticker_broker)."""
    if inst.vehicle == "cfd_only":
        return False, "solo disponible como derivado/CFD para minoristas (prohibido por las reglas)", None
    if inst.asset_class == "crypto":
        rule = kraken_rules.get(inst.kraken_pair)
        if not rule:
            return False, "sin reglas de exchange disponibles", None
        min_eur = max(rule["costmin"], rule["ordermin"] * price_eur)
        if min_eur > budget:
            return False, f"orden mínima real en Kraken ≈ {min_eur:.2f} € > capital {budget:.2f} €", None
        return False, "exchange cripto no integrado para operar (falta cuenta)", None
    if not inst.isin:
        return False, "sin ISIN", None
    if getattr(broker, "name", "") == "trading212":
        try:
            ticker = broker.resolve_ticker(inst.isin, inst.currency)
        except Exception as exc:  # noqa: BLE001
            return False, f"no se pudo consultar instrumentos del broker: {exc}", None
        if not ticker:
            return False, "no disponible en Trading 212 para esta cuenta", None
        return True, "disponible en Trading 212 (fraccionado)", ticker
    return True, "simulado (disponibilidad real se verifica al conectar Trading 212)", inst.isin


def scan(broker, settings: Settings, budget: float, universe: list[Instrument] | None = None) -> dict:
    universe = universe or UNIVERSE
    results, errors = [], []
    kraken_rules: dict = {}
    pairs = [i.kraken_pair for i in universe if i.kraken_pair]
    if pairs:
        try:
            kraken_rules = md.kraken_pair_rules(pairs)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"kraken reglas: {exc}")
    fx_cache: dict[str, float] = {}
    blocked = research_lab.blocked_strategies(settings.data_dir)
    for inst in universe:
        try:
            df, source = md.fetch_daily(inst.symbol, inst.kraken_pair)
            if inst.currency not in fx_cache:
                fx_cache[inst.currency] = md.eur_per_unit(inst.currency)
            rate = fx_cache[inst.currency]
            snap = ta.snapshot(df)
            price = snap["close"]
            age = (datetime.now(timezone.utc) - df.index[-1].to_pydatetime()).total_seconds() / 86400
            rt = round_trip_pct(inst, settings)
            bt = se.evaluate_all(df, cost_per_side=rt / 200, blocked=blocked,
                                  aggressive=settings.aggressive)
            best = se.best_strategy(bt)
            ok, why, ticker = _feasibility(inst, broker, kraken_rules, price * rate, budget, settings)
            results.append({
                "symbol": inst.symbol, "name": inst.name, "asset_class": inst.asset_class,
                "currency": inst.currency, "source": source, "price": price, "eur_rate": rate,
                "price_eur": price * rate, "data_age_days": round(age, 1),
                "liquidity_eur_day": round(ta.liquidity_eur(df, rate)),
                "atr": float(ta.atr(df).iloc[-1]), "technical": snap,
                "round_trip_cost_pct": round(rt, 3),
                "executable": ok, "feasibility": why, "broker_ticker": ticker,
                "best_strategy": best.strategy if best else None,
                "best_score": best.score if best else None,
                "signal_now": best.current_signal if best else 0,
                "expected_edge_pct": round(best.avg_trade * 100, 3) if best else 0.0,
                "strategies": [r.as_dict() for r in bt[:4]],
                "signals_by_strategy": {r.strategy: r.current_signal for r in bt},
            })
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{inst.symbol}: {exc}")
            log.warning("scan %s: %s", inst.symbol, exc)
    candidates = [r for r in results if r["executable"] and r["best_strategy"] and r["signal_now"] == 1]
    candidates.sort(key=lambda r: r["best_score"], reverse=True)
    return {"ts": datetime.now(timezone.utc).isoformat(), "results": results,
            "candidates": [c["symbol"] for c in candidates], "errors": errors}
