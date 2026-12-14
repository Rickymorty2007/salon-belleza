"""Métricas de rendimiento por modo (real / demo / simulado)."""
from __future__ import annotations

from .config import INITIAL_CAPITAL_EUR
from .database import Database


def metrics(db: Database, mode: str) -> dict:
    eq = db.query("SELECT ts, equity_eur FROM equity WHERE mode=? ORDER BY id", (mode,))
    closed = db.query("SELECT pnl_eur FROM positions WHERE mode=? AND status='closed'", (mode,))
    fees = db.one("SELECT COALESCE(SUM(entry_fees_eur),0)+COALESCE(SUM(exit_fees_eur),0) f FROM positions WHERE mode=?",
                  (mode,))["f"]
    current = eq[-1]["equity_eur"] if eq else INITIAL_CAPITAL_EUR
    peak, mdd = INITIAL_CAPITAL_EUR, 0.0
    for row in eq:
        peak = max(peak, row["equity_eur"])
        mdd = min(mdd, row["equity_eur"] / peak - 1)
    wins = [p["pnl_eur"] for p in closed if p["pnl_eur"] > 0]
    return {
        "mode": mode,
        "initial_eur": INITIAL_CAPITAL_EUR,
        "equity_eur": round(current, 4),
        "pnl_eur": round(current - INITIAL_CAPITAL_EUR, 4),
        "return_pct": round((current / INITIAL_CAPITAL_EUR - 1) * 100, 2),
        "max_drawdown_pct": round(mdd * 100, 2),
        "closed_trades": len(closed),
        "win_rate_pct": round(len(wins) / len(closed) * 100, 1) if closed else None,
        "fees_eur": round(float(fees), 4),
        "equity_curve": [(r["ts"], round(r["equity_eur"], 4)) for r in eq[-500:]],
    }
