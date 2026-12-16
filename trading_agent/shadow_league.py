"""Liga de carteras fantasma: prueba HACIA DELANTE con 10 € ficticios cada una.

Un backtest siempre puede estar sobreajustado; la única prueba honesta es ver cómo
funciona una regla con datos que aún no existían cuando se diseñó. Esta liga arranca
varias carteras ficticias el mismo día y las actualiza una vez al día:

- spy_mantener:      comprar y mantener el S&P 500 (la referencia a batir).
- mundo_mantener:    comprar y mantener a partes iguales EE. UU., Europa, emergentes y oro.
- rotacion_momentum: lo que elija rotation_lab (top 3 por momentum, mensual).
- grandes_inversores: consenso de los 13F (los 5 valores con más fondos detrás).

Todo es SIMULADO. Ninguna cartera envía órdenes.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from . import market_data as md

CAPITAL = 10.0
COST_PER_SIDE = 0.0015
WORLD = ["SPY", "EFA", "EEM", "GLD"]


def _targets(lab: Path) -> dict[str, list[str]]:
    t: dict[str, list[str]] = {"spy_mantener": ["SPY"], "mundo_mantener": WORLD}
    rot = lab / "rotation.json"
    if rot.exists():
        t["rotacion_momentum"] = json.loads(rot.read_text(encoding="utf-8")).get("current_picks", [])
    sm = lab / "smart_money.json"
    if sm.exists():
        cons = json.loads(sm.read_text(encoding="utf-8")).get("consensus", [])
        t["grandes_inversores"] = [tk for _, tk, _ in cons if tk][:5]
    return t


def _value(p: dict, prices: dict[str, float]) -> float:
    return p["cash"] + sum(u * prices[s] for s, u in p["units"].items() if s in prices)


def _rebalance(p: dict, target: list[str], prices: dict[str, float]) -> None:
    """Vende lo que sobra y reparte el valor a partes iguales (con coste por lado)."""
    if sorted(target) == sorted(p["units"]) or not all(s in prices for s in target + list(p["units"])):
        return
    cash = p["cash"]
    for s, u in p["units"].items():
        cash += u * prices[s] * (1 - COST_PER_SIDE)
    p["units"] = {}
    if target:
        each = cash / len(target)
        for s in target:
            p["units"][s] = each * (1 - COST_PER_SIDE) / prices[s]
        cash = 0.0
    p["cash"] = cash
    p["trades"] = p.get("trades", 0) + 1


def update(lab: Path, price_of=None, today: str | None = None) -> dict:
    today = today or datetime.now(timezone.utc).date().isoformat()
    path = lab / "league.json"
    league = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"started": today, "teams": {}}
    targets = _targets(lab)
    # Se repite el mismo día si alguna cartera aún no ha podido invertir (p. ej. fallo de datos)
    pending = any(t and not league["teams"].get(n, {}).get("units") for n, t in targets.items())
    if league.get("last_update") == today and not pending:
        return league
    # "6mo": _clean exige al menos 60 velas
    price_of = price_of or (lambda s: float(md.yahoo_daily(s, "6mo")["close"].iloc[-1]))
    prices: dict[str, float] = {}
    for s in {x for v in targets.values() for x in v} | {x for t in league["teams"].values() for x in t["units"]}:
        try:
            prices[s] = price_of(s)  # precio en la divisa del activo; se mide en % (sin FX)
        except Exception:  # noqa: BLE001
            pass
    for name, target in targets.items():
        team = league["teams"].setdefault(name, {"cash": CAPITAL, "units": {}, "history": [], "since": today})
        _rebalance(team, target, prices)
        if all(s in prices for s in team["units"]):
            hist = [h for h in team["history"] if h[0] != today]
            team["history"] = (hist + [[today, round(_value(team, prices), 4)]])[-800:]
    league["last_update"] = today
    lab.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(league, indent=1, ensure_ascii=False), encoding="utf-8")
    (lab / "LEAGUE.md").write_text(render(league), encoding="utf-8")
    return league


def render(league: dict) -> str:
    rows = []
    for name, t in league["teams"].items():
        v = t["history"][-1][1] if t["history"] else CAPITAL
        rows.append((v, name, t))
    rows.sort(reverse=True)
    L = ["# Liga de carteras fantasma (SIMULADO, 10 € ficticios cada una)", "",
         f"Desde {league['started']} · actualizado {league.get('last_update')}", "",
         "| # | Cartera | Valor | Resultado | Cambios | Posiciones |", "|---|---|---|---|---|---|"]
    for i, (v, name, t) in enumerate(rows, 1):
        L.append(f"| {i} | {name} | {v:.2f} € | {(v / CAPITAL - 1) * 100:+.2f} % | {t.get('trades', 0)} | "
                 f"{', '.join(t['units']) or 'efectivo'} |")
    L += ["", "Hacen falta meses de datos para sacar conclusiones; semanas sueltas son ruido."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    lg = update(Path(sys.argv[1] if len(sys.argv) > 1 else "state/lab"))
    print(json.dumps({k: (t["history"][-1][1] if t["history"] else None) for k, t in lg["teams"].items()}))
