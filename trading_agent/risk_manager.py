"""Gestor de riesgo y modelo de costes. Tiene la última palabra sobre cualquier orden."""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

from .config import (ALLOW_DERIVATIVES, ALLOW_LEVERAGE, ALLOW_SHORT, HARD_CAP_EUR, INITIAL_CAPITAL_EUR,
                     KILL_SWITCH_FRACTION, PAPER_CAPITAL_EUR, Instrument, Settings)

# Diferencial (spread) completo estimado, en %, por tipo de activo líquido.
SPREAD_PCT = {"etf": 0.10, "stock": 0.10, "commodity": 0.15, "crypto": 0.20, "forex": 0.02}
# Comisión explícita por operación (%). Trading 212 Invest: 0. Kraken (cripto): 0,40 % taker.
COMMISSION_PCT = {"crypto": 0.40}
# Impuestos a las transacciones financieras al COMPRAR (por país del ISIN).
FTT_BUY_PCT = {"ES": 0.20, "FR": 0.40, "IT": 0.10}


@dataclass
class CostEstimate:
    notional_eur: float
    commission_eur: float
    spread_eur: float
    fx_eur: float
    tax_eur: float

    @property
    def total_eur(self) -> float:
        return self.commission_eur + self.spread_eur + self.fx_eur + self.tax_eur

    @property
    def pct(self) -> float:
        return self.total_eur / self.notional_eur * 100 if self.notional_eur else math.inf

    def as_dict(self) -> dict:
        return {"importe_eur": round(self.notional_eur, 4), "comision_eur": round(self.commission_eur, 4),
                "diferencial_eur": round(self.spread_eur, 4), "cambio_divisa_eur": round(self.fx_eur, 4),
                "impuestos_eur": round(self.tax_eur, 4), "total_eur": round(self.total_eur, 4),
                "total_pct": round(self.pct, 3)}


def side_cost(inst: Instrument, notional_eur: float, side: str, settings: Settings) -> CostEstimate:
    """Coste de UNA operación (compra o venta) en Trading 212 Invest (comisión 0)."""
    spread = notional_eur * SPREAD_PCT.get(inst.asset_class, 0.2) / 200
    commission = notional_eur * COMMISSION_PCT.get(inst.asset_class, 0.0) / 100
    fx = notional_eur * settings.fx_fee_pct / 100 if inst.currency != "EUR" else 0.0
    tax = notional_eur * FTT_BUY_PCT.get(inst.isin[:2], 0.0) / 100 if side == "buy" and inst.isin else 0.0
    return CostEstimate(notional_eur, commission, spread, fx, tax)


def round_trip_pct(inst: Instrument, settings: Settings) -> float:
    return side_cost(inst, 1.0, "buy", settings).pct + side_cost(inst, 1.0, "sell", settings).pct


@dataclass
class EntryPlan:
    ok: bool
    reasons: list[str] = field(default_factory=list)
    quantity: float = 0.0
    notional_eur: float = 0.0
    limit_price: float = 0.0
    stop_price: float = 0.0
    take_profit: float = 0.0
    buy_cost: CostEstimate | None = None
    round_trip_cost_eur: float = 0.0
    max_total_outlay_eur: float = 0.0

    def as_dict(self) -> dict:
        d = {k: v for k, v in self.__dict__.items() if k != "buy_cost"}
        d["coste_compra"] = self.buy_cost.as_dict() if self.buy_cost else None
        return d


class RiskManager:
    def __init__(self, settings: Settings):
        self.s = settings
        assert not (ALLOW_LEVERAGE or ALLOW_SHORT or ALLOW_DERIVATIVES), "configuración prohibida"

    def plan_entry(self, inst: Instrument, price: float, eur_rate: float, atr_value: float,
                   available_eur: float, equity_eur: float, open_positions: int,
                   trades_last_week: int, last_loss_at: str | None, expected_edge_pct: float,
                   data_age_days: float, capital_eur: float = INITIAL_CAPITAL_EUR) -> EntryPlan:
        """Calcula y valida una compra. `price` en divisa del activo; eur_rate = EUR por unidad."""
        r: list[str] = []
        if inst.vehicle == "cfd_only":
            r.append("solo negociable con derivados/CFD (prohibido)")
        if open_positions > 0:
            r.append("ya hay una posición abierta (capital insuficiente para diversificar)")
        # capital_eur > 1 € solo se admite en el libro simulado (paper)
        cap = min(capital_eur, PAPER_CAPITAL_EUR) if capital_eur > HARD_CAP_EUR else capital_eur
        kill = cap * KILL_SWITCH_FRACTION
        if equity_eur < kill:
            r.append(f"interruptor de seguridad: capital {equity_eur:.3f} € < {kill:.2f} €")
        if trades_last_week >= self.s.max_trades_per_week:
            r.append("límite semanal de operaciones alcanzado (control de costes)")
        if last_loss_at:
            since = datetime.now(timezone.utc) - datetime.fromisoformat(last_loss_at)
            if since < timedelta(days=self.s.cooldown_days_after_loss):
                r.append("periodo de enfriamiento tras una pérdida")
        if data_age_days > self.s.max_data_age_days:
            r.append(f"datos desactualizados ({data_age_days:.0f} días)")

        # Presupuesto: nunca más del límite duro ni del efectivo del propio agente.
        budget = max(0.0, min(available_eur, cap + max(0.0, equity_eur - cap)))
        rt_pct = round_trip_pct(inst, self.s)
        # El diferencial va implícito en el precio de ejecución (lo acota el precio límite);
        # del presupuesto solo se reservan los cargos explícitos: cambio de divisa e impuestos.
        c1 = side_cost(inst, 1.0, "buy", self.s)
        explicit_pct = (c1.commission_eur + c1.fx_eur + c1.tax_eur) * 100
        limit_price = price * (1 + self.s.limit_slippage_pct / 100)
        unit_eur = limit_price * eur_rate
        qty = math.floor(budget / (1 + explicit_pct / 100) / unit_eur * 1e6) / 1e6 if unit_eur > 0 else 0.0
        order_value_limit = qty * unit_eur                 # valor de la orden al precio límite
        max_outlay = order_value_limit * (1 + explicit_pct / 100)
        notional = qty * price * eur_rate                  # valor esperado al precio actual
        if order_value_limit < self.s.min_order_eur - 0.001:  # tolerancia de redondeo
            r.append(f"importe {order_value_limit:.3f} € inferior al mínimo de orden {self.s.min_order_eur} €")
        if max_outlay > budget + 1e-9:
            r.append("el desembolso máximo superaría el capital disponible")
        if rt_pct > self.s.max_round_trip_cost_pct:
            r.append(f"costes ida+vuelta {rt_pct:.2f} % demasiado altos")
        if expected_edge_pct < 2 * rt_pct:
            r.append(f"ventaja esperada {expected_edge_pct:.2f} % < 2× costes ({2 * rt_pct:.2f} %)")

        stop_dist = min(2.0 * atr_value, price * self.s.max_stop_pct / 100)
        stop = price - stop_dist
        tp = price + 2.0 * stop_dist                      # relación beneficio/riesgo 2:1
        if stop_dist <= 0:
            r.append("ATR no válido")
        buy = side_cost(inst, notional, "buy", self.s)
        return EntryPlan(ok=not r, reasons=r, quantity=qty, notional_eur=notional,
                         limit_price=limit_price, stop_price=stop, take_profit=tp, buy_cost=buy,
                         round_trip_cost_eur=notional * rt_pct / 100, max_total_outlay_eur=max_outlay)

    @staticmethod
    def exit_reason(position: dict, price: float, strategy_signal: int, atr_value: float) -> str | None:
        if price <= position["stop_price"]:
            return "stop-loss"
        if price >= position["take_profit"]:
            return "objetivo de beneficio"
        if strategy_signal == 0:
            return "señal de salida de la estrategia"
        return None

    @staticmethod
    def trail_stop(position: dict, price: float, atr_value: float) -> float:
        """Stop dinámico: sube con el precio, nunca baja."""
        return max(position["stop_price"], price - 2.5 * atr_value)
