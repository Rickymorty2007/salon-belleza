"""Laboratorio de investigación (bot de aprendizaje semanal).

Pone a prueba cada estrategia del motor con datos públicos gratuitos:
muchos activos y hasta 20 años de historia. Contesta tres preguntas:

1. ¿Gana a "comprar y mantener" el mismo activo, una vez descontados los costes?
2. ¿Es constante año tras año o solo tuvo unos pocos años buenos?
3. ¿Se distingue de la suerte? Prueba de azar: la misma secuencia de
   operaciones se desplaza en el tiempo al azar (200 veces). Si muchas
   versiones desplazadas lo hacen igual de bien, la estrategia no tiene ventaja.

El veredicto se guarda en lab/findings.json. El agente deja de usar las
estrategias que el laboratorio califica como "sin_evidencia". Las
estrategias tienen parámetros fijos y el laboratorio nunca los optimiza:
solo filtra. Así se evita el sobreajuste. El rendimiento pasado no garantiza
nada.
"""
from __future__ import annotations

import json
import math
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import market_data as md
from . import strategy_engine as se
from .config import UNIVERSE

# Universo de investigación: el del agente más activos líquidos y de larga
# historia (solo para aprender; no se opera con ellos).
EXTRA = [
    "SPY", "QQQ", "IWM", "EFA", "EEM", "GLD", "TLT", "VNQ", "XLK", "XLF",
    "XLE", "XLV", "XLP", "JNJ", "KO", "PG", "JPM", "XOM", "AMZN", "GOOGL",
    "REP.MC", "OR.PA", "XOM", "PG", "JNJ",
    "NESN.SW", "^GDAXI", "^STOXX50E",
]
RANDOM_SHIFTS = 200
YEARS = 20
MIN_DAYS = 750


def research_symbols() -> list[tuple[str, str]]:
    base = [(i.symbol, i.asset_class) for i in UNIVERSE if i.vehicle != "cfd_only"]
    seen = {s for s, _ in base}
    extra = [s for s in dict.fromkeys(EXTRA) if s not in seen]
    return base + [(s, "stock") for s in extra]


def _cost(asset_class: str) -> float:
    # Coste por lado conservador (comisión + diferencial + impuestos).
    return 0.004 if asset_class == "crypto" else 0.0015


def _sharpe(x: np.ndarray) -> float:
    sd = x.std()
    return float(x.mean() / sd * math.sqrt(252)) if sd > 0 else 0.0


def study_asset(df: pd.DataFrame, cost: float, rng: np.random.Generator) -> dict:
    ret = df["close"].pct_change().fillna(0.0)
    bh = ret.to_numpy()
    out = {"bh_sharpe": _sharpe(bh), "strategies": {}}
    years = ret.index.year
    for name, fn in se.STRATEGIES.items():
        pos = fn(df).fillna(0.0).clip(0, 1).shift(1).fillna(0.0).to_numpy()
        r = ret.to_numpy()

        def net_of(p: np.ndarray) -> np.ndarray:
            turn = np.abs(np.diff(p, prepend=0.0))
            return p * r - turn * cost

        net = net_of(pos)
        sh = _sharpe(net)
        # Prueba de azar: desplazamientos circulares (misma exposición y
        # misma duración de las operaciones, momentos distintos).
        n = len(pos)
        shifts = rng.integers(60, n - 60, RANDOM_SHIFTS) if n > 200 else []
        null = [_sharpe(net_of(np.roll(pos, k))) for k in shifts]
        p_value = (1 + sum(s >= sh for s in null)) / (1 + len(null)) if null else 1.0
        # Comparación año a año con comprar y mantener
        yr = pd.DataFrame({"s": net, "b": bh, "y": years}).groupby("y")
        per_year = yr.apply(lambda g: pd.Series({
            "s": float((1 + g["s"]).prod() - 1), "b": float((1 + g["b"]).prod() - 1)}))
        beats = float((per_year["s"] > per_year["b"]).mean()) if len(per_year) else 0.0
        positive = float((per_year["s"] > 0).mean()) if len(per_year) else 0.0
        eq = np.cumprod(1 + net)
        out["strategies"][name] = {
            "sharpe": sh, "sharpe_vs_bh": sh - out["bh_sharpe"], "p_value": p_value,
            "years_beating_bh": beats, "years_positive": positive,
            "max_drawdown": float((eq / np.maximum.accumulate(eq) - 1).min()),
            "exposure": float(pos.mean()),
        }
    return out


def verdict(rows: list[dict]) -> tuple[str, str]:
    """Veredicto a partir de los resultados de la estrategia en todos los activos."""
    n = len(rows)
    if n < 5:
        return "dudosa", "pocos activos con datos"
    sig = np.mean([r["p_value"] < 0.10 for r in rows])
    excess = float(np.median([r["sharpe_vs_bh"] for r in rows]))
    beats = float(np.median([r["years_beating_bh"] for r in rows]))
    if sig >= 0.25 and excess > 0 and beats >= 0.5:
        return "con_evidencia", (f"supera al azar en {sig:.0%} de activos y mejora el riesgo/rentabilidad "
                                 "de comprar y mantener")
    if sig <= 0.15 and excess < 0:
        return "sin_evidencia", (f"solo supera al azar en {sig:.0%} de activos (≈ lo esperable por suerte) "
                                 "y rinde peor que comprar y mantener")
    return "dudosa", f"supera al azar en {sig:.0%} de activos; Sharpe frente a mantener {excess:+.2f}"


def run(out_dir: Path, seed: int = 7, symbols: list[tuple[str, str]] | None = None,
        loader=None) -> dict:
    rng = np.random.default_rng(seed)
    loader = loader or (lambda s: md.yahoo_daily(s, f"{YEARS}y"))
    per_asset, errors = {}, []
    for sym, cls in symbols or research_symbols():
        try:
            df = loader(sym)
            if len(df) < MIN_DAYS:
                errors.append(f"{sym}: historia corta")
                continue
            per_asset[sym] = study_asset(df, _cost(cls), rng) | {"days": len(df), "class": cls}
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{sym}: {exc}")
    summary = {}
    for name in se.STRATEGIES:
        rows = [a["strategies"][name] for a in per_asset.values()]
        v, why = verdict(rows)
        summary[name] = {
            "verdict": v, "reason": why, "assets": len(rows),
            "median_sharpe": round(float(np.median([r["sharpe"] for r in rows])), 3) if rows else None,
            "median_sharpe_vs_bh": round(float(np.median([r["sharpe_vs_bh"] for r in rows])), 3) if rows else None,
            "share_beating_luck": round(float(np.mean([r["p_value"] < 0.10 for r in rows])), 3) if rows else None,
            "median_years_beating_bh": round(float(np.median([r["years_beating_bh"] for r in rows])), 3) if rows else None,
            "median_max_drawdown": round(float(np.median([r["max_drawdown"] for r in rows])), 3) if rows else None,
        }
    findings = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "assets_studied": len(per_asset), "errors": errors, "strategies": summary,
        "median_bh_sharpe": round(float(np.median([a["bh_sharpe"] for a in per_asset.values()])), 3)
        if per_asset else None,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "findings.json").write_text(json.dumps(findings, indent=1, ensure_ascii=False), encoding="utf-8")
    with (out_dir / "history.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"at": findings["generated_at"],
                             "verdicts": {k: v["verdict"] for k, v in summary.items()}}) + "\n")
    (out_dir / "LAB.md").write_text(render(findings), encoding="utf-8")
    return findings


def render(f: dict) -> str:
    icon = {"con_evidencia": "🟢", "dudosa": "🟡", "sin_evidencia": "🔴"}
    lines = [
        "# 🔬 Laboratorio de trading (datos reales, simulación)",
        "",
        f"Actualizado: {f['generated_at']} · Activos estudiados: {f['assets_studied']} · "
        f"hasta {YEARS} años de historia · prueba de azar con {RANDOM_SHIFTS} versiones aleatorias.",
        "",
        f"Referencia «comprar y mantener»: Sharpe mediano {f['median_bh_sharpe']}.",
        "",
        "| Estrategia | Veredicto | Sharpe | vs mantener | Supera al azar | Años mejor que mantener | Caída máx. |",
        "|---|---|---|---|---|---|---|",
    ]
    for name, s in f["strategies"].items():
        pct = (lambda x: f"{x:.0%}" if x is not None else "—")
        lines.append(f"| {name} | {icon[s['verdict']]} {s['verdict']} | {s['median_sharpe']} | "
                     f"{s['median_sharpe_vs_bh']} | {pct(s['share_beating_luck'])} | "
                     f"{pct(s['median_years_beating_bh'])} | {pct(s['median_max_drawdown'])} |")
    lines += [
        "",
        "🔴 = el agente deja de usarla. «Supera al azar» = activos en los que la estrategia lo hace mejor "
        "que el 90 % de sus versiones aleatorias (por pura suerte saldría ≈10 %).",
        "",
        "Lo que se aprende aquí son probabilidades, no certezas: el pasado no garantiza el futuro.",
    ]
    if f["errors"]:
        lines += ["", f"Activos sin datos: {len(f['errors'])}"]
    return "\n".join(lines) + "\n"


def blocked_strategies(data_dir: Path) -> set[str]:
    p = Path(data_dir) / "lab" / "findings.json"
    try:
        f = json.loads(p.read_text(encoding="utf-8"))
        return {k for k, v in f.get("strategies", {}).items() if v.get("verdict") == "sin_evidencia"}
    except (OSError, ValueError):
        return set()


if __name__ == "__main__":
    import sys
    res = run(Path(sys.argv[1] if len(sys.argv) > 1 else "state/lab"))
    print(json.dumps({k: v["verdict"] for k, v in res["strategies"].items()}, ensure_ascii=False))
