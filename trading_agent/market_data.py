"""Datos de mercado gratuitos y públicos (sin clave):

* Yahoo Finance (gráficos diarios): acciones, ETF, divisas, futuros, cripto.
* Stooq (CSV): respaldo para acciones/ETF/divisas.
* Kraken (API pública): velas de cripto y reglas reales de orden mínima.

Todas las peticiones tienen reintentos con espera exponencial.
"""
from __future__ import annotations

import io
import logging
import time
from typing import Callable

import pandas as pd
import requests

log = logging.getLogger(__name__)
UA = {"User-Agent": "Mozilla/5.0 (compatible; trading-agent/1.0)"}
COLUMNS = ["open", "high", "low", "close", "volume"]


class DataError(RuntimeError):
    pass


def http_get(url: str, params: dict | None = None, retries: int = 3, timeout: int = 20) -> requests.Response:
    last: Exception | None = None
    for attempt in range(retries):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=timeout)
            if r.status_code == 429 or r.status_code >= 500:
                raise DataError(f"HTTP {r.status_code} en {url}")
            r.raise_for_status()
            return r
        except Exception as exc:  # noqa: BLE001 - reintentamos cualquier fallo de red
            last = exc
            time.sleep(1.5 * (2 ** attempt))
    raise DataError(f"Fallo al obtener {url}: {last}")


def _clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df[COLUMNS].apply(pd.to_numeric, errors="coerce")
    df = df.dropna(subset=["close"])
    df["volume"] = df["volume"].fillna(0.0)
    df = df[~df.index.duplicated(keep="last")].sort_index()
    if len(df) < 60:
        raise DataError("histórico insuficiente")
    return df


def yahoo_daily(symbol: str, rng: str = "3y") -> pd.DataFrame:
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
    data = http_get(url, {"range": rng, "interval": "1d", "includePrePost": "false"}).json()
    res = (data.get("chart") or {}).get("result")
    if not res:
        raise DataError(f"Yahoo sin datos para {symbol}: {data.get('chart', {}).get('error')}")
    res = res[0]
    q = res["indicators"]["quote"][0]
    idx = pd.to_datetime(res["timestamp"], unit="s", utc=True).normalize()
    df = pd.DataFrame({c: q.get(c) for c in COLUMNS}, index=idx)
    return _clean(df)


def stooq_daily(symbol: str) -> pd.DataFrame:
    s = symbol.lower().replace("=x", "").replace("-", "")
    if "." not in s and len(s) <= 5 and not symbol.endswith("=X"):
        s = s + ".us"
    r = http_get("https://stooq.com/q/d/l/", {"s": s, "i": "d"})
    if "Date" not in r.text[:50]:
        raise DataError(f"Stooq sin datos para {symbol}")
    df = pd.read_csv(io.StringIO(r.text))
    df.columns = [c.lower() for c in df.columns]
    if "volume" not in df:
        df["volume"] = 0.0
    df.index = pd.to_datetime(df.pop("date"), utc=True)
    return _clean(df.tail(800))


def kraken_daily(pair: str) -> pd.DataFrame:
    data = http_get("https://api.kraken.com/0/public/OHLC", {"pair": pair, "interval": 1440}).json()
    if data.get("error"):
        raise DataError(f"Kraken: {data['error']}")
    key = next(k for k in data["result"] if k != "last")
    rows = data["result"][key]
    df = pd.DataFrame(rows, columns=["t", "open", "high", "low", "close", "vwap", "volume", "count"])
    df.index = pd.to_datetime(df["t"].astype(int), unit="s", utc=True)
    return _clean(df)


def kraken_pair_rules(pairs: list[str]) -> dict[str, dict]:
    """Reglas reales de Kraken: orden mínima (ordermin, costmin) y comisiones."""
    data = http_get("https://api.kraken.com/0/public/AssetPairs", {"pair": ",".join(pairs)}).json()
    if data.get("error"):
        raise DataError(f"Kraken: {data['error']}")
    out = {}
    for _, v in data["result"].items():
        out[v.get("altname")] = {
            "ordermin": float(v.get("ordermin") or 0),
            "costmin": float(v.get("costmin") or 0),
            "taker_fee_pct": float(v["fees"][0][1]) if v.get("fees") else None,
        }
    return out


def fetch_daily(symbol: str, kraken_pair: str = "") -> tuple[pd.DataFrame, str]:
    """Devuelve (velas, fuente). Prueba varias fuentes en orden."""
    sources: list[tuple[str, Callable[[], pd.DataFrame]]] = [("yahoo", lambda: yahoo_daily(symbol))]
    if kraken_pair:
        sources.insert(0, ("kraken", lambda: kraken_daily(kraken_pair)))
    else:
        sources.append(("stooq", lambda: stooq_daily(symbol)))
    errors = []
    for name, fn in sources:
        try:
            return fn(), name
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{name}: {exc}")
    raise DataError("; ".join(errors))


def eur_per_unit(currency: str) -> float:
    """Euros por 1 unidad de `currency` (precio de cierre más reciente)."""
    if currency == "EUR":
        return 1.0
    df, _ = fetch_daily(f"EUR{currency}=X")
    return 1.0 / float(df["close"].iloc[-1])
