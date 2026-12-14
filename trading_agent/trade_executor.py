"""Ejecutor de órdenes con protección frente a duplicados y fallos.

Flujo seguro:
1. Se registra la orden en SQLite como SUBMITTING ANTES de enviarla.
2. Se envía al broker y se guarda su id/estado.
3. En cada ejecución se reconcilian las órdenes pendientes; nunca se envía
   una orden nueva mientras haya otra sin resolver (la API no es idempotente).
"""
from __future__ import annotations

import json
import logging
from datetime import datetime, timedelta, timezone

from .database import Database, now_iso
from .portfolio_manager import PortfolioManager
from .risk_manager import EntryPlan, side_cost

log = logging.getLogger(__name__)
OPEN_STATES = ("SUBMITTING", "NEW", "PARTIALLY_FILLED", "LOCAL", "CONFIRMED", "WORKING")


class TradeExecutor:
    def __init__(self, db: Database, broker, pm: PortfolioManager, settings, alerts=None):
        self.db, self.broker, self.pm, self.s, self.alerts = db, broker, pm, settings, alerts

    def pending_orders(self) -> list[dict]:
        q = ",".join("?" * len(OPEN_STATES))
        return self.db.query(f"SELECT * FROM orders WHERE mode=? AND status IN ({q})", (self.pm.mode, *OPEN_STATES))

    def _record(self, inst, ticker: str, side: str, qty: float, limit: float | None, ctx: dict) -> int:
        return self.db.execute(
            "INSERT INTO orders(ts,mode,is_real,broker,symbol,broker_ticker,side,quantity,limit_price,status,raw,updated_at)"
            " VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
            (now_iso(), self.pm.mode, int(self.pm.is_real), self.broker.name, inst.symbol, ticker, side, qty, limit,
             "SUBMITTING", json.dumps(ctx, default=str), now_iso()))

    def _update(self, oid: int, res) -> None:
        self.db.execute("UPDATE orders SET broker_order_id=?, status=?, filled_quantity=?, fill_price=?, updated_at=? WHERE id=?",
                        (res.order_id, res.status, res.filled_quantity, res.fill_price, now_iso(), oid))

    # -- entradas -----------------------------------------------------------
    def buy(self, inst, row: dict, plan: EntryPlan, strategy: str) -> dict:
        ticker = row["broker_ticker"]
        ctx = {"inst": inst.__dict__, "eur_rate": row["eur_rate"], "stop": plan.stop_price,
               "tp": plan.take_profit, "strategy": strategy, "plan": plan.as_dict()}
        oid = self._record(inst, ticker, "buy", plan.quantity, plan.limit_price, ctx)
        try:
            res = self.broker.place_order(ticker, plan.quantity, row["price"], "buy", limit_price=plan.limit_price)
        except Exception as exc:
            # Un error de red tras enviar podría haber creado la orden: se deja en SUBMITTING para reconciliar.
            self.db.log_error("trade_executor.buy", str(exc))
            if "HTTP 4" in str(exc):
                self.db.execute("UPDATE orders SET status='REJECTED', updated_at=? WHERE id=?", (now_iso(), oid))
            raise
        self._update(oid, res)
        if res.status == "FILLED":
            self._apply_fill(oid)
        return {"order_id": oid, "status": res.status}

    # -- salidas --------------------------------------------------------------
    def sell(self, inst, position: dict, price: float, eur_rate: float, reason: str) -> dict:
        ctx = {"inst": inst.__dict__, "eur_rate": eur_rate, "position_id": position["id"], "reason": reason,
               "price": price}
        oid = self._record(inst, position["broker_ticker"], "sell", position["quantity"], None, ctx)
        try:
            res = self.broker.place_order(position["broker_ticker"], position["quantity"], price, "sell")
        except Exception as exc:
            self.db.log_error("trade_executor.sell", str(exc))
            if "HTTP 4" in str(exc):
                self.db.execute("UPDATE orders SET status='REJECTED', updated_at=? WHERE id=?", (now_iso(), oid))
            raise
        self._update(oid, res)
        if res.status == "FILLED":
            self._apply_fill(oid)
        return {"order_id": oid, "status": res.status}

    # -- aplicar ejecución al libro ------------------------------------------
    def _apply_fill(self, oid: int) -> None:
        o = self.db.one("SELECT * FROM orders WHERE id=?", (oid,))
        ctx = json.loads(o["raw"])
        from .config import Instrument
        inst = Instrument(**ctx["inst"])
        rate = ctx["eur_rate"]
        qty = o["filled_quantity"] or o["quantity"]
        px_eur = (o["fill_price"] or o["limit_price"] or ctx.get("price")) * rate
        fees = side_cost(inst, qty * px_eur, o["side"], self.s)
        explicit = fees.commission_eur + fees.fx_eur + fees.tax_eur
        if o["side"] == "buy":
            self.pm.open(inst.symbol, o["broker_ticker"], qty, px_eur, explicit,
                         ctx["stop"] * rate, ctx["tp"] * rate, ctx["strategy"])
        else:
            pnl = self.pm.close(ctx["position_id"], px_eur, explicit, ctx["reason"])
            ctx["pnl_eur"] = pnl
        self.db.execute("UPDATE orders SET status='FILLED', fees_eur=?, value_eur=?, raw=?, updated_at=? WHERE id=?",
                        (explicit, qty * px_eur, json.dumps(ctx, default=str), now_iso(), oid))
        if self.alerts:
            self.alerts.trade(o, qty, px_eur, explicit, ctx)

    def reconcile(self) -> list[str]:
        """Resuelve órdenes pendientes consultando al broker. Nunca reenvía."""
        notes = []
        for o in self.pending_orders():
            age = datetime.now(timezone.utc) - datetime.fromisoformat(o["ts"])
            res = None
            if o["broker_order_id"]:
                try:
                    res = self.broker.get_order(o["broker_order_id"])
                except Exception as exc:  # noqa: BLE001
                    notes.append(f"orden {o['id']}: no se pudo consultar ({exc})")
                    continue
            if res is None and hasattr(self.broker, "order_history"):
                res = self._from_history(o)
            if res is None:
                if age > timedelta(hours=2) and o["status"] == "SUBMITTING":
                    self.db.execute("UPDATE orders SET status='UNKNOWN', updated_at=? WHERE id=?", (now_iso(), o["id"]))
                    notes.append(f"orden {o['id']}: estado desconocido, revisar manualmente en el broker")
                    if self.alerts:
                        self.alerts.error("reconciliación", f"Orden {o['id']} en estado desconocido; revísala en Trading 212.")
                continue
            self._update(o["id"], res)
            if res.status == "FILLED":
                self._apply_fill(o["id"])
                notes.append(f"orden {o['id']} ejecutada")
            elif res.status in ("NEW", "WORKING", "CONFIRMED") and age > timedelta(hours=26):
                try:
                    self.broker.cancel(res.order_id)
                    self.db.execute("UPDATE orders SET status='CANCELLED', updated_at=? WHERE id=?", (now_iso(), o["id"]))
                    notes.append(f"orden {o['id']} cancelada por no ejecutarse")
                except Exception as exc:  # noqa: BLE001
                    notes.append(f"orden {o['id']}: fallo al cancelar ({exc})")
        return notes

    def _from_history(self, o: dict):
        from .broker_connector import Trading212Broker
        try:
            items = self.broker.order_history(limit=20)
        except Exception:  # noqa: BLE001
            return None
        for it in items:
            order = it.get("order", it)
            fill = it.get("fill", {})
            if order.get("ticker") != o["broker_ticker"]:
                continue
            if o["broker_order_id"] and str(order.get("id")) != str(o["broker_order_id"]):
                continue
            created = order.get("createdAt") or order.get("dateCreated") or ""
            if created and created[:19] < o["ts"][:19]:
                continue
            merged = {**order, "fillPrice": fill.get("price") or order.get("fillPrice"),
                      "filledQuantity": fill.get("quantity") or order.get("filledQuantity")}
            return Trading212Broker._parse(merged)
        return None
