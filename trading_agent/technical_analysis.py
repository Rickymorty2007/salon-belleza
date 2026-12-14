"""Indicadores técnicos implementados con pandas (sin dependencias de pago)."""
from __future__ import annotations

import numpy as np
import pandas as pd


def sma(s: pd.Series, n: int) -> pd.Series:
    return s.rolling(n, min_periods=n).mean()


def ema(s: pd.Series, n: int) -> pd.Series:
    return s.ewm(span=n, adjust=False, min_periods=n).mean()


def rsi(close: pd.Series, n: int = 14) -> pd.Series:
    delta = close.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    rs = gain / loss.replace(0, np.nan)
    out = 100 - 100 / (1 + rs)
    return out.where(loss != 0, 100.0)


def macd(close: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> pd.DataFrame:
    line = ema(close, fast) - ema(close, slow)
    sig = line.ewm(span=signal, adjust=False, min_periods=signal).mean()
    return pd.DataFrame({"macd": line, "signal": sig, "hist": line - sig})


def atr(df: pd.DataFrame, n: int = 14) -> pd.Series:
    prev = df["close"].shift(1)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - prev).abs(), (df["low"] - prev).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()


def volatility(close: pd.Series, n: int = 20) -> pd.Series:
    """Volatilidad anualizada de los rendimientos diarios."""
    return close.pct_change().rolling(n).std() * np.sqrt(252)


def roc(close: pd.Series, n: int) -> pd.Series:
    return close.pct_change(n)


def donchian(df: pd.DataFrame, n: int) -> pd.DataFrame:
    return pd.DataFrame({"upper": df["high"].rolling(n).max(), "lower": df["low"].rolling(n).min()})


def support_resistance(df: pd.DataFrame, lookback: int = 60) -> tuple[float, float]:
    """Soporte/resistencia simples: mínimos y máximos recientes relevantes."""
    w = df.tail(lookback)
    return float(w["low"].quantile(0.05)), float(w["high"].quantile(0.95))


def liquidity_eur(df: pd.DataFrame, eur_rate: float = 1.0, n: int = 20) -> float:
    """Volumen negociado medio diario en euros."""
    return float((df["close"] * df["volume"]).tail(n).mean() * eur_rate)


def snapshot(df: pd.DataFrame) -> dict:
    """Resumen técnico del último día (para registro y panel)."""
    c = df["close"]
    m = macd(c)
    sup, res = support_resistance(df)
    last = float(c.iloc[-1])
    return {
        "close": last,
        "sma50": float(sma(c, 50).iloc[-1]) if len(c) >= 50 else None,
        "sma200": float(sma(c, 200).iloc[-1]) if len(c) >= 200 else None,
        "rsi14": round(float(rsi(c).iloc[-1]), 1),
        "macd_hist": float(m["hist"].iloc[-1]),
        "atr_pct": round(float(atr(df).iloc[-1] / last * 100), 2),
        "vol_ann_pct": round(float(volatility(c).iloc[-1] * 100), 1),
        "roc63_pct": round(float(roc(c, 63).iloc[-1] * 100), 2) if len(c) > 63 else None,
        "support": sup,
        "resistance": res,
        "trend": "alcista" if len(c) >= 200 and last > sma(c, 200).iloc[-1] else "bajista/indefinida",
    }
