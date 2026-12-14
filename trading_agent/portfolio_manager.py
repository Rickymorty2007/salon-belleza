"""Contabilidad propia del agente (independiente del saldo total del broker).

El agente solo puede usar su capital: 1 € inicial + beneficios/pérdidas
realizados. Aunque la cuenta del broker tuviera más dinero, no lo toca.
Cada modo (paper/demo/live) tiene su propio libro separado.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from .config import INITIAL_CAPITAL_EUR
from .database import Database, now_iso


class PortfolioManager:
    def __init__(self, db: Database, mode: str):
        self.db, self.mode = db, mode
        self.is_real = mode == "live"

    def open_positions(self) -> list[dict]:
        return self.db.query("SELECT * FROM positions WHERE mode=? AND status='open'", (self.mode,))

    def closed_positions(self) -> list[dict]:
        return self.db.query("SELECT * FROM positions WHERE mode=? AND status='closed' ORDER BY closed_at", (self.mode,))

    def realized_pnl(self) -> float:
        return sum(p["pnl_eur"] or 0 for p in self.closed_positions())

    def cash(self) -> float:
        invested = sum(p["entry_value_eur"] + p["entry_fees_eur"] for p in self.open_positions())
        return INITIAL_CAPITAL_EUR + self.realized_pnl() - invested

    def equity(self, prices_eur: dict[str, float]) -> tuple[float, float]:
        pos_value = sum(p["quantity"] * prices_eur.get(p["symbol"], p["entry_price"])
                        for p in self.open_positions())
        return self.cash(), pos_value

    def fees_paid(self) -> float:
        row = self.db.one("SELECT COALESCE(SUM(entry_fees_eur),0)+COALESCE(SUM(exit_fees_eur),0) f "
                          "FROM positions WHERE mode=?", (self.mode,))
        return float(row["f"]) if row else 0.0

    def trades_last_week(self) -> int:
        since = (datetime.now(timezone.utc) - timedelta(days=7)).isoformat()
        row = self.db.one("SELECT COUNT(*) n FROM orders WHERE mode=? AND ts>=? AND status IN ('FILLED','PARTIALLY_FILLED','NEW')",
                          (self.mode, since))
        return int(row["n"]) if row else 0

    def last_loss_at(self) -> str | None:
        row = self.db.one("SELECT closed_at FROM positions WHERE mode=? AND status='closed' AND pnl_eur<0 "
                          "ORDER BY closed_at DESC LIMIT 1", (self.mode,))
        return row["closed_at"] if row else None

    # -- mutaciones -------------------------------------------------------------
    def open(self, symbol: str, ticker: str, qty: float, price_eur: float, fees: float,
             stop: float, tp: float, strategy: str) -> int:
        return self.db.execute(
            "INSERT INTO positions(mode,is_real,symbol,broker_ticker,quantity,entry_price,entry_value_eur,"
            "entry_fees_eur,stop_price,take_profit,strategy,opened_at,status) VALUES(?,?,?,?,?,?,?,?,?,?,?,?, 'open')",
            (self.mode, int(self.is_real), symbol, ticker, qty, price_eur, qty * price_eur, fees, stop, tp,
             strategy, now_iso()))

    def close(self, pos_id: int, exit_price_eur: float, fees: float, reason: str) -> float:
        p = self.db.one("SELECT * FROM positions WHERE id=?", (pos_id,))
        value = p["quantity"] * exit_price_eur
        pnl = value - fees - p["entry_value_eur"] - p["entry_fees_eur"]
        self.db.execute("UPDATE positions SET status='closed', closed_at=?, exit_price=?, exit_value_eur=?, "
                        "exit_fees_eur=?, pnl_eur=?, exit_reason=? WHERE id=?",
                        (now_iso(), exit_price_eur, value, fees, pnl, reason, pos_id))
        return pnl

    def update_stop(self, pos_id: int, stop: float) -> None:
        self.db.execute("UPDATE positions SET stop_price=? WHERE id=?", (stop, pos_id))
