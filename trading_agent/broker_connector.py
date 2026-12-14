"""Conectores de broker.

* PaperBroker: simulación local (operaciones SIMULADAS).
* Trading212Broker: API oficial de Trading 212 (cuenta Invest).
    - demo:  https://demo.trading212.com/api/v0  (cuenta de práctica, dinero ficticio)
    - live:  https://live.trading212.com/api/v0  (dinero REAL)
  Autenticación HTTP Basic (API key = usuario, API secret = contraseña),
  leídas de variables de entorno. Nunca se escriben en el código.

Notas verificadas en la documentación pública de Trading 212:
  - La API solo funciona en cuentas Invest y Stocks ISA (no CFD).
  - Venta = cantidad negativa en la orden.
  - La orden de mercado NO es idempotente: el ejecutor nunca reenvía una orden
    sin reconciliar antes con el broker.
  - Límites de peticiones estrictos (instrumentos: 1/50 s, efectivo: 1/2 s).
"""
from __future__ import annotations

import base64
import json
import logging
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import requests

log = logging.getLogger(__name__)


class BrokerError(RuntimeError):
    pass


@dataclass
class OrderResult:
    order_id: str
    status: str               # NEW | FILLED | PARTIALLY_FILLED | CANCELLED | REJECTED
    filled_quantity: float
    fill_price: float | None
    raw: dict


class PaperBroker:
    """Broker simulado: rellena al precio de mercado más el diferencial estimado."""
    name = "paper"
    is_real = False

    def __init__(self) -> None:
        self._n = 0

    def check_connection(self) -> dict:
        return {"ok": True, "broker": "paper", "detail": "simulación local"}

    def resolve_ticker(self, isin: str, currency: str) -> str | None:
        return isin or None

    def place_order(self, ticker: str, quantity: float, price: float, side: str,
                    limit_price: float | None = None, spread_pct: float = 0.1) -> OrderResult:
        self._n += 1
        slip = 1 + spread_pct / 200 if side == "buy" else 1 - spread_pct / 200
        fill = price * slip
        if side == "buy" and limit_price is not None and fill > limit_price:
            return OrderResult(f"paper-{self._n}", "CANCELLED", 0.0, None, {"reason": "límite no alcanzado"})
        return OrderResult(f"paper-{self._n}", "FILLED", abs(quantity), fill, {"simulated": True})

    def get_order(self, order_id: str) -> OrderResult | None:
        return None


class Trading212Broker:
    name = "trading212"

    def __init__(self, key: str, secret: str, env: str = "demo", cache_dir: Path | None = None):
        if not key:
            raise BrokerError("Falta T212_API_KEY (configúrala como Secret en GitHub)")
        if env not in ("demo", "live"):
            raise BrokerError("env debe ser demo o live")
        self.env = env
        self.is_real = env == "live"
        self.base = f"https://{env}.trading212.com/api/v0"
        token = base64.b64encode(f"{key}:{secret}".encode()).decode() if secret else None
        self.session = requests.Session()
        self.session.headers["Authorization"] = f"Basic {token}" if token else key
        self.session.headers["Content-Type"] = "application/json"
        self.cache_dir = cache_dir
        self._instruments: list[dict] | None = None

    # -- HTTP ---------------------------------------------------------------
    def _req(self, method: str, path: str, body: dict | None = None, retries: int = 3) -> Any:
        url = self.base + path
        for attempt in range(retries):
            try:
                r = self.session.request(method, url, data=json.dumps(body) if body else None, timeout=25)
            except requests.RequestException as exc:
                if attempt == retries - 1:
                    raise BrokerError(f"Red: {exc}") from exc
                time.sleep(2 ** attempt)
                continue
            if r.status_code == 429:
                wait = float(r.headers.get("x-ratelimit-reset-in", 0) or 0) or 5 * (attempt + 1)
                # Las órdenes no son idempotentes: un 429 en POST implica que NO se creó.
                time.sleep(min(wait, 60))
                continue
            if r.status_code in (401, 403):
                raise BrokerError(f"Credenciales rechazadas ({r.status_code}). Revisa la clave y sus permisos.")
            if r.status_code >= 400:
                raise BrokerError(f"HTTP {r.status_code} {method} {path}: {r.text[:300]}")
            return r.json() if r.text else {}
        raise BrokerError(f"Límite de peticiones agotado en {path}")

    # -- Cuenta ---------------------------------------------------------------
    def account_info(self) -> dict:
        return self._req("GET", "/equity/account/info")

    def account_cash(self) -> dict:
        return self._req("GET", "/equity/account/cash")

    def portfolio(self) -> list[dict]:
        return self._req("GET", "/equity/portfolio")

    def check_connection(self) -> dict:
        info = self.account_info()
        cash = self.account_cash()
        return {"ok": True, "broker": f"trading212-{self.env}", "currency": info.get("currencyCode"),
                "free_cash": cash.get("free"), "total": cash.get("total")}

    # -- Instrumentos -------------------------------------------------------
    def instruments(self) -> list[dict]:
        if self._instruments is not None:
            return self._instruments
        cache = self.cache_dir / f"t212_instruments_{self.env}.json" if self.cache_dir else None
        if cache and cache.exists() and time.time() - cache.stat().st_mtime < 86400:
            self._instruments = json.loads(cache.read_text())
            return self._instruments
        self._instruments = self._req("GET", "/equity/metadata/instruments")
        if cache:
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_text(json.dumps(self._instruments))
        return self._instruments

    def resolve_ticker(self, isin: str, currency: str) -> str | None:
        """Busca el ticker real de Trading 212 por ISIN, prefiriendo la divisa indicada."""
        if not isin:
            return None
        matches = [i for i in self.instruments() if i.get("isin") == isin]
        if not matches:
            return None
        matches.sort(key=lambda i: (i.get("currencyCode") != currency, i.get("ticker", "")))
        return matches[0]["ticker"]

    def instrument(self, ticker: str) -> dict | None:
        return next((i for i in self.instruments() if i.get("ticker") == ticker), None)

    # -- Órdenes --------------------------------------------------------------
    def place_order(self, ticker: str, quantity: float, price: float, side: str,
                    limit_price: float | None = None, spread_pct: float = 0.0) -> OrderResult:
        qty = round(abs(quantity), 6)
        signed = qty if side == "buy" else -qty
        if limit_price is not None:
            body = {"ticker": ticker, "quantity": signed, "limitPrice": round(limit_price, 4),
                    "timeValidity": "DAY"}
            raw = self._req("POST", "/equity/orders/limit", body, retries=1)
        else:
            raw = self._req("POST", "/equity/orders/market", {"ticker": ticker, "quantity": signed}, retries=1)
        return self._parse(raw)

    def get_order(self, order_id: str) -> OrderResult | None:
        try:
            return self._parse(self._req("GET", f"/equity/orders/{order_id}"))
        except BrokerError as exc:
            if "404" in str(exc):
                return None   # ya no está pendiente: se reconcilia por cartera/historial
            raise

    def order_history(self, limit: int = 20) -> list[dict]:
        data = self._req("GET", f"/equity/history/orders?limit={limit}")
        return data.get("items", []) if isinstance(data, dict) else data

    def cancel(self, order_id: str) -> None:
        self._req("DELETE", f"/equity/orders/{order_id}")

    @staticmethod
    def _parse(raw: dict) -> OrderResult:
        return OrderResult(
            order_id=str(raw.get("id") or raw.get("orderId") or ""),
            status=str(raw.get("status") or "NEW").upper(),
            filled_quantity=abs(float(raw.get("filledQuantity") or 0)),
            fill_price=float(raw["fillPrice"]) if raw.get("fillPrice") else None,
            raw=raw,
        )


def build_broker(settings) -> PaperBroker | Trading212Broker:
    if settings.mode == "paper":
        return PaperBroker()
    env = "live" if settings.mode == "live" else "demo"
    return Trading212Broker(settings.t212_key, settings.t212_secret, env, settings.data_dir / "cache")
