"""Persistencia SQLite: decisiones, operaciones, posiciones, errores, ejecuciones."""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    started_at TEXT, finished_at TEXT, mode TEXT, status TEXT, summary TEXT
);
CREATE TABLE IF NOT EXISTS decisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT, mode TEXT, is_real INTEGER, symbol TEXT, action TEXT,
    strategy TEXT, reason TEXT, details TEXT
);
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT, mode TEXT, is_real INTEGER, broker TEXT, broker_order_id TEXT,
    symbol TEXT, broker_ticker TEXT, side TEXT, quantity REAL, limit_price REAL,
    status TEXT, filled_quantity REAL, fill_price REAL, fees_eur REAL,
    value_eur REAL, raw TEXT, updated_at TEXT
);
CREATE TABLE IF NOT EXISTS positions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mode TEXT, is_real INTEGER, symbol TEXT, broker_ticker TEXT,
    quantity REAL, entry_price REAL, entry_value_eur REAL, entry_fees_eur REAL,
    stop_price REAL, take_profit REAL, strategy TEXT,
    opened_at TEXT, closed_at TEXT, exit_price REAL, exit_value_eur REAL,
    exit_fees_eur REAL, pnl_eur REAL, status TEXT, exit_reason TEXT
);
CREATE TABLE IF NOT EXISTS equity (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT, mode TEXT, is_real INTEGER, cash_eur REAL, positions_eur REAL, equity_eur REAL
);
CREATE TABLE IF NOT EXISTS errors (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT, component TEXT, message TEXT
);
CREATE TABLE IF NOT EXISTS scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT, ts TEXT, payload TEXT
);
CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY, value TEXT);
"""


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


class Database:
    def __init__(self, path: Path | str):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.path))
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)
        self.conn.commit()

    # -- genérico ---------------------------------------------------------
    def execute(self, sql: str, params: tuple = ()) -> int:
        cur = self.conn.execute(sql, params)
        self.conn.commit()
        return cur.lastrowid

    def query(self, sql: str, params: tuple = ()) -> list[dict[str, Any]]:
        return [dict(r) for r in self.conn.execute(sql, params).fetchall()]

    def one(self, sql: str, params: tuple = ()) -> dict[str, Any] | None:
        rows = self.query(sql, params)
        return rows[0] if rows else None

    def close(self) -> None:
        self.conn.close()

    # -- kv ---------------------------------------------------------------
    def get(self, key: str, default: Any = None) -> Any:
        row = self.one("SELECT value FROM kv WHERE key=?", (key,))
        return json.loads(row["value"]) if row else default

    def set(self, key: str, value: Any) -> None:
        self.execute("INSERT INTO kv(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                     (key, json.dumps(value, default=str)))

    # -- dominio ----------------------------------------------------------
    def log_decision(self, mode: str, is_real: bool, symbol: str, action: str,
                     strategy: str, reason: str, details: dict | None = None) -> None:
        self.execute("INSERT INTO decisions(ts,mode,is_real,symbol,action,strategy,reason,details) VALUES(?,?,?,?,?,?,?,?)",
                     (now_iso(), mode, int(is_real), symbol, action, strategy, reason,
                      json.dumps(details or {}, default=str)))

    def log_error(self, component: str, message: str) -> None:
        self.execute("INSERT INTO errors(ts,component,message) VALUES(?,?,?)", (now_iso(), component, message[:2000]))

    def log_equity(self, mode: str, is_real: bool, cash: float, pos: float) -> None:
        self.execute("INSERT INTO equity(ts,mode,is_real,cash_eur,positions_eur,equity_eur) VALUES(?,?,?,?,?,?)",
                     (now_iso(), mode, int(is_real), cash, pos, cash + pos))
