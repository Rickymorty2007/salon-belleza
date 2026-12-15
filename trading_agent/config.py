"""Configuración del agente.

Las credenciales NUNCA se escriben aquí: se leen de variables de entorno
(en GitHub Actions, de los "Secrets" del repositorio).
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# LÍMITES DUROS (no configurables por entorno: protegen el capital)
# ---------------------------------------------------------------------------
INITIAL_CAPITAL_EUR = 1.0      # capital inicial
HARD_CAP_EUR = 1.0             # dinero aportado máximo; nunca se añade más
# Capital FICTICIO solo para el libro simulado local (paper). No es dinero real
# y no afecta a demo/live, que siguen limitados a HARD_CAP_EUR.
PAPER_CAPITAL_EUR = 10.0
KILL_SWITCH_FRACTION = 0.85    # bajo el 85 % del capital inicial no se abren posiciones
ALLOW_LEVERAGE = False
ALLOW_SHORT = False
ALLOW_DERIVATIVES = False


def capital_for(mode: str) -> float:
    """Capital inicial del libro: 10 € ficticios en paper; 1 € en demo/live."""
    return PAPER_CAPITAL_EUR if mode == "paper" else INITIAL_CAPITAL_EUR


def _env(name: str, default: str = "") -> str:
    return os.environ.get(name, default).strip()


def _envf(name: str, default: float) -> float:
    try:
        return float(_env(name, str(default)))
    except ValueError:
        return default


@dataclass(frozen=True)
class Instrument:
    symbol: str            # identificador interno / Yahoo Finance
    name: str
    asset_class: str       # stock | etf | crypto | forex | commodity
    currency: str          # divisa de cotización
    isin: str = ""         # para resolver el ticker real en Trading 212
    kraken_pair: str = ""  # par de Kraken (cripto)
    vehicle: str = "spot"  # spot | etc | cfd_only


# Universo analizado. Incluye los 5 tipos de mercado. Solo se ejecuta lo que
# un broker compatible permita con el capital disponible (lo decide el
# market_scanner con datos reales del broker, no esta lista).
UNIVERSE: list[Instrument] = [
    # ETF UCITS en EUR (Xetra) – sin coste de cambio de divisa
    Instrument("SXR8.DE", "iShares Core S&P 500 (Acc)", "etf", "EUR", "IE00B5BMR087"),
    Instrument("VWCE.DE", "Vanguard FTSE All-World (Acc)", "etf", "EUR", "IE00BK5BQT80"),
    Instrument("EUNL.DE", "iShares Core MSCI World (Acc)", "etf", "EUR", "IE00B4L5Y983"),
    Instrument("SXRV.DE", "iShares Nasdaq 100 (Acc)", "etf", "EUR", "IE00B53SZB19"),
    # Materias primas vía ETC (no derivado: respaldado físicamente)
    Instrument("4GLD.DE", "Xetra-Gold (oro físico)", "commodity", "EUR", "DE000A0S9GB0", vehicle="etc"),
    # Acciones europeas en EUR
    Instrument("ASML.AS", "ASML Holding", "stock", "EUR", "NL0010273215"),
    Instrument("SAP.DE", "SAP", "stock", "EUR", "DE0007164600"),
    Instrument("ITX.MC", "Inditex", "stock", "EUR", "ES0148396007"),
    Instrument("SAN.MC", "Banco Santander", "stock", "EUR", "ES0113900J37"),
    Instrument("IBE.MC", "Iberdrola", "stock", "EUR", "ES0144580Y14"),
    Instrument("BBVA.MC", "BBVA", "stock", "EUR", "ES0113211835"),
    Instrument("TEF.MC", "Telefónica", "stock", "EUR", "ES0178430E18"),
    Instrument("MC.PA", "LVMH", "stock", "EUR", "FR0000121014"),
    Instrument("SIE.DE", "Siemens", "stock", "EUR", "DE0007236101"),
    Instrument("ALV.DE", "Allianz", "stock", "EUR", "DE0008404005"),
    # Acciones EE. UU. (USD: coste de cambio de divisa)
    Instrument("AAPL", "Apple", "stock", "USD", "US0378331005"),
    Instrument("MSFT", "Microsoft", "stock", "USD", "US5949181045"),
    Instrument("NVDA", "NVIDIA", "stock", "USD", "US67066G1040"),
    Instrument("AMZN", "Amazon", "stock", "USD", "US0231351067"),
    Instrument("GOOGL", "Alphabet", "stock", "USD", "US02079K3059"),
    Instrument("META", "Meta Platforms", "stock", "USD", "US30303M1027"),
    Instrument("BRK-B", "Berkshire Hathaway B", "stock", "USD", "US0846707026"),
    Instrument("JPM", "JPMorgan Chase", "stock", "USD", "US46625H1005"),
    Instrument("KO", "Coca-Cola", "stock", "USD", "US1912161007"),
    Instrument("V", "Visa", "stock", "USD", "US92826C8394"),
    # Criptomonedas (exchange al contado)
    Instrument("BTC-EUR", "Bitcoin", "crypto", "EUR", kraken_pair="XBTEUR"),
    Instrument("ETH-EUR", "Ether", "crypto", "EUR", kraken_pair="ETHEUR"),
    Instrument("SOL-EUR", "Solana", "crypto", "EUR", kraken_pair="SOLEUR"),
    Instrument("XRP-EUR", "XRP", "crypto", "EUR", kraken_pair="XRPEUR"),
    # Divisas (solo negociables como CFD en brokers minoristas -> prohibido)
    Instrument("EURUSD=X", "EUR/USD", "forex", "USD", vehicle="cfd_only"),
    Instrument("EURGBP=X", "EUR/GBP", "forex", "GBP", vehicle="cfd_only"),
    # Materias primas en futuros (solo referencia de mercado; derivados -> prohibido)
    Instrument("CL=F", "Petróleo WTI (futuro)", "commodity", "USD", vehicle="cfd_only"),
]


@dataclass
class Settings:
    # paper = simulado | demo = cuenta práctica Trading 212 | live = dinero real
    mode: str = field(default_factory=lambda: _env("TRADING_MODE", "paper").lower())
    t212_key: str = field(default_factory=lambda: _env("T212_API_KEY"))
    t212_secret: str = field(default_factory=lambda: _env("T212_API_SECRET"))
    # Autorización expresa del titular para operar con dinero real
    live_authorized: bool = field(
        default_factory=lambda: _env("LIVE_TRADING_AUTHORIZED").lower() in ("si", "sí", "yes", "true", "1"))
    data_dir: Path = field(default_factory=lambda: Path(_env("AGENT_STATE_DIR", "state")))
    # Costes (estimaciones prudentes; el FX de Trading 212 es 0,15 % por conversión)
    fx_fee_pct: float = field(default_factory=lambda: _envf("FX_FEE_PCT", 0.15))
    min_order_eur: float = field(default_factory=lambda: _envf("MIN_ORDER_EUR", 1.0))
    # Riesgo
    max_round_trip_cost_pct: float = 1.0      # nunca pagar >1 % ida+vuelta
    max_stop_pct: float = 8.0                 # stop-loss máximo
    max_trades_per_week: int = 3
    cooldown_days_after_loss: int = 3
    max_data_age_days: int = 5
    limit_slippage_pct: float = 0.30          # margen del precio límite de compra
    github_token: str = field(default_factory=lambda: _env("GITHUB_TOKEN"))
    github_repo: str = field(default_factory=lambda: _env("GITHUB_REPOSITORY"))
    telegram_token: str = field(default_factory=lambda: _env("TELEGRAM_BOT_TOKEN"))
    telegram_chat: str = field(default_factory=lambda: _env("TELEGRAM_CHAT_ID"))
    # Perfil de riesgo: "agresivo" solo se aplica al libro simulado (paper).
    # Demo y real siempre usan el perfil prudente.
    risk_profile: str = field(default_factory=lambda: _env("RISK_PROFILE", "agresivo").lower())

    def __post_init__(self):
        if self.aggressive:
            self.max_stop_pct = 12.0
            self.max_trades_per_week = 6
            self.cooldown_days_after_loss = 1

    @property
    def aggressive(self) -> bool:
        return self.mode == "paper" and self.risk_profile == "agresivo"

    @property
    def is_real(self) -> bool:
        return self.mode == "live"

    @property
    def db_path(self) -> Path:
        return self.data_dir / "agent.db"
