"""Panel de control: genera DASHBOARD.md (se ve bien en la app móvil de GitHub)
y dashboard.html (página autónoma, apta para móvil)."""
from __future__ import annotations

import html
import json
from pathlib import Path

from . import performance_monitor as pm
from .database import Database

MODE_LABEL = {"live": "💶 REAL", "demo": "🧪 SIMULADO (cuenta demo Trading 212)", "paper": "🧪 SIMULADO (local)"}


def _f(x, nd=4, suf=""):
    return "—" if x is None else f"{x:.{nd}f}{suf}"


def collect(db: Database, active_mode: str) -> dict:
    modes = [m["mode"] for m in db.query("SELECT DISTINCT mode FROM equity")] or [active_mode]
    if active_mode not in modes:
        modes.append(active_mode)
    scan = db.one("SELECT ts,payload FROM scans ORDER BY id DESC LIMIT 1")
    return {
        "active_mode": active_mode,
        "metrics": {m: pm.metrics(db, m) for m in sorted(modes, key=lambda m: m != "live")},
        "positions": db.query("SELECT * FROM positions WHERE status='open' ORDER BY opened_at DESC"),
        "orders": db.query("SELECT * FROM orders ORDER BY id DESC LIMIT 30"),
        "decisions": db.query("SELECT ts,mode,is_real,symbol,action,strategy,reason FROM decisions ORDER BY id DESC LIMIT 40"),
        "errors": db.query("SELECT ts,component,message FROM errors ORDER BY id DESC LIMIT 10"),
        "last_run": db.one("SELECT * FROM runs ORDER BY id DESC LIMIT 1"),
        "connection": db.get("connection", {}),
        "scan": json.loads(scan["payload"]) if scan else None,
    }


def render_markdown(d: dict) -> str:
    L = ["# 🤖 Agente de trading — Panel", ""]
    lr = d["last_run"] or {}
    conn = d["connection"] or {}
    L += [f"**Modo activo:** {MODE_LABEL.get(d['active_mode'], d['active_mode'])}  ",
          f"**Última actividad:** {lr.get('finished_at') or lr.get('started_at') or '—'} UTC — estado `{lr.get('status', '—')}`  ",
          f"**Conexión broker:** {'✅' if conn.get('ok') else '❌'} {conn.get('broker', '—')} {conn.get('detail', '')}  ",
          "**Laboratorio (aprendizaje semanal):** [lab/LAB.md](lab/LAB.md) · **Grandes inversores:** [lab/SMART_MONEY.md](lab/SMART_MONEY.md) · **Rotación:** [lab/ROTATION.md](lab/ROTATION.md) · **Liga fantasma:** [lab/LEAGUE.md](lab/LEAGUE.md)", ""]
    for mode, m in d["metrics"].items():
        L += [f"## {MODE_LABEL.get(mode, mode)}", "",
              "| Capital inicial | Capital actual | Beneficio/Pérdida | Rentabilidad | Comisiones/costes | Operaciones cerradas | Caída máx. |",
              "|---|---|---|---|---|---|---|",
              f"| {_f(m['initial_eur'], 2)} € | {_f(m['equity_eur'])} € | {m['pnl_eur']:+.4f} € | {m['return_pct']:+.2f} % "
              f"| {_f(m['fees_eur'])} € | {m['closed_trades']} | {m['max_drawdown_pct']:.2f} % |", ""]
    L += ["## Posiciones abiertas", ""]
    if d["positions"]:
        L += ["| Tipo | Activo | Cantidad | Entrada € | Stop € | Objetivo € | Estrategia |", "|---|---|---|---|---|---|---|"]
        for p in d["positions"]:
            L.append(f"| {'REAL' if p['is_real'] else 'SIMULADA'} | {p['symbol']} | {p['quantity']:.6f} | {p['entry_price']:.4f} "
                     f"| {p['stop_price']:.4f} | {p['take_profit']:.4f} | {p['strategy']} |")
    else:
        L.append("Ninguna: el capital está en efectivo.")
    L += ["", "## Operaciones", ""]
    if d["orders"]:
        L += ["| Fecha | Tipo | Lado | Activo | Cantidad | Precio | Estado | Costes € |", "|---|---|---|---|---|---|---|---|"]
        for o in d["orders"]:
            L.append(f"| {o['ts'][:16]} | {'**REAL**' if o['is_real'] else 'simulada'} | {o['side']} | {o['symbol']} "
                     f"| {o['quantity']:.6f} | {_f(o['fill_price'] or o['limit_price'])} | {o['status']} | {_f(o['fees_eur'])} |")
    else:
        L.append("Todavía no hay operaciones.")
    if d["scan"]:
        L += ["", f"## Activos analizados ({d['scan']['ts'][:16]} UTC)", "",
              "| Activo | Clase | Precio € | Tendencia | RSI | Mejor estrategia | Señal | Coste i+v | ¿Ejecutable? |",
              "|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(d["scan"]["results"], key=lambda r: (not r["executable"], -(r["best_score"] or -99))):
            t = r["technical"]
            L.append(f"| {r['symbol']} | {r['asset_class']} | {r['price_eur']:.2f} | {t['trend']} | {t['rsi14']} "
                     f"| {r['best_strategy'] or 'ninguna válida'} | {'🟢 compra' if r['signal_now'] else '⚪ espera'} "
                     f"| {r['round_trip_cost_pct']:.2f} % | {'✅' if r['executable'] else '❌ ' + r['feasibility']} |")
        if d["scan"]["errors"]:
            L += ["", "Fuentes con fallos: " + "; ".join(d["scan"]["errors"][:8])]
    L += ["", "## Historial de decisiones", "", "| Fecha | Tipo | Activo | Decisión | Motivo |", "|---|---|---|---|---|"]
    for x in d["decisions"]:
        L.append(f"| {x['ts'][:16]} | {'REAL' if x['is_real'] else 'sim.'} | {x['symbol']} | {x['action']} | {x['reason'][:140]} |")
    if d["errors"]:
        L += ["", "## Errores recientes", ""] + [f"- {e['ts'][:16]} `{e['component']}`: {e['message'][:200]}" for e in d["errors"]]
    L += ["", "_Los resultados históricos no garantizan resultados futuros._"]
    return "\n".join(L) + "\n"


def render_html(md_text: str, d: dict) -> str:
    curve = {m: v["equity_curve"] for m, v in d["metrics"].items()}
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Agente de trading</title>
<style>body{{font-family:system-ui,sans-serif;margin:0;padding:12px;background:#0f1115;color:#e6e6e6;font-size:14px}}
pre{{white-space:pre-wrap;word-break:break-word;font-family:inherit}}</style></head>
<body><pre>{html.escape(md_text)}</pre>
<script type="application/json" id="curve">{html.escape(json.dumps(curve))}</script></body></html>"""


def write(db: Database, out_dir: Path, active_mode: str) -> Path:
    d = collect(db, active_mode)
    md = render_markdown(d)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "DASHBOARD.md").write_text(md, encoding="utf-8")
    (out_dir / "dashboard.html").write_text(render_html(md, d), encoding="utf-8")
    return out_dir / "DASHBOARD.md"
