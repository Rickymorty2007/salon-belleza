import math

import numpy as np
import pandas as pd
import pytest

from trading_agent import market_data as md
from trading_agent import strategy_engine as se
from trading_agent import technical_analysis as ta
from trading_agent.config import UNIVERSE, Instrument, Settings
from trading_agent.risk_manager import RiskManager, round_trip_pct, side_cost


def make_df(n=800, drift=0.0006, vol=0.012, seed=1, start=100.0):
    rng = np.random.default_rng(seed)
    r = rng.normal(drift, vol, n)
    close = start * np.exp(np.cumsum(r))
    idx = pd.date_range(end=pd.Timestamp.now(tz="UTC").normalize(), periods=n, freq="D")
    return pd.DataFrame({"open": close, "high": close * 1.005, "low": close * 0.995, "close": close,
                         "volume": rng.integers(1e5, 1e6, n).astype(float)}, index=idx)


ETF = Instrument("SXR8.DE", "S&P500", "etf", "EUR", "IE00B5BMR087")
USD = Instrument("AAPL", "Apple", "stock", "USD", "US0378331005")
ESP = Instrument("SAN.MC", "Santander", "stock", "EUR", "ES0113900J37")


def test_rsi_bounds_and_macd():
    df = make_df()
    r = ta.rsi(df["close"]).dropna()
    assert ((r >= 0) & (r <= 100)).all()
    m = ta.macd(df["close"]).dropna()
    assert np.allclose(m["hist"], m["macd"] - m["signal"])


def test_backtest_has_no_lookahead():
    df = make_df()
    base = se.backtest(df, "tendencia_sma_20_50", 0.0005)
    # Cambiar el último precio no puede alterar el resultado de periodos anteriores
    df2 = df.copy()
    df2.iloc[-1, df2.columns.get_loc("close")] *= 1.5
    sig1 = se.STRATEGIES["tendencia_sma_20_50"](df).shift(1)
    sig2 = se.STRATEGIES["tendencia_sma_20_50"](df2).shift(1)
    assert sig1.iloc[:-1].equals(sig2.iloc[:-1])
    assert math.isfinite(base.sharpe)


def test_random_walk_rarely_qualifies():
    # Sin tendencia, ninguna estrategia debería aprobar (protección contra sobreajuste)
    qualified = 0
    for seed in range(8):
        res = se.evaluate_all(make_df(drift=0.0, seed=seed), 0.0005)
        qualified += any(r.qualified and r.strategy != "mantener_sobre_sma200" for r in res)
    assert qualified <= 2


def test_costs():
    s = Settings()
    assert side_cost(ETF, 1.0, "buy", s).fx_eur == 0
    assert side_cost(USD, 1.0, "buy", s).fx_eur == pytest.approx(0.0015)
    assert side_cost(ESP, 1.0, "buy", s).tax_eur == pytest.approx(0.002)
    assert side_cost(ESP, 1.0, "sell", s).tax_eur == 0
    assert round_trip_pct(USD, s) > round_trip_pct(ETF, s)


def plan(inst=ETF, price=100.0, rate=1.0, available=1.0, equity=1.0, **kw):
    args = dict(atr_value=1.5, open_positions=0, trades_last_week=0, last_loss_at=None,
                expected_edge_pct=3.0, data_age_days=1)
    args.update(kw)
    return RiskManager(Settings()).plan_entry(inst, price, rate, args["atr_value"], available, equity,
                                              args["open_positions"], args["trades_last_week"],
                                              args["last_loss_at"], args["expected_edge_pct"], args["data_age_days"])


def test_never_exceeds_one_euro():
    for inst, rate in ((ETF, 1.0), (USD, 0.92), (ESP, 1.0)):
        p = plan(inst=inst, rate=rate, available=5.0, equity=1.0)  # aunque haya más dinero en el broker
        assert p.max_total_outlay_eur <= 1.0 + 1e-9


def test_entry_ok_for_eur_etf():
    p = plan()
    assert p.ok, p.reasons
    assert p.quantity > 0 and p.stop_price < 100 < p.take_profit
    assert (p.take_profit - 100) / (100 - p.stop_price) == pytest.approx(2.0)


def test_rejections():
    assert not plan(available=0.5).ok                         # bajo el mínimo de orden
    assert not plan(open_positions=1).ok
    assert not plan(equity=0.8).ok                            # interruptor de seguridad
    assert not plan(expected_edge_pct=0.05).ok                # no cubre costes
    assert not plan(data_age_days=10).ok
    fx = Instrument("EURUSD=X", "EURUSD", "forex", "USD", vehicle="cfd_only")
    assert any("CFD" in r for r in plan(inst=fx).reasons)


def test_full_cycle_paper(tmp_path, monkeypatch):
    from trading_agent import agent
    trend = make_df(drift=0.0015, vol=0.008, seed=3)
    monkeypatch.setattr(md, "fetch_daily", lambda sym, kp="": (trend, "test"))
    monkeypatch.setattr(md, "eur_per_unit", lambda c: 1.0)
    monkeypatch.setattr(md, "kraken_pair_rules", lambda pairs: {p: {"ordermin": 0.0001, "costmin": 0.5,
                                                                    "taker_fee_pct": 0.4} for p in pairs})
    monkeypatch.setenv("TRADING_MODE", "paper")
    s = Settings()
    s.data_dir = tmp_path
    for _ in range(2):
        assert agent.run(s) == 0
    from trading_agent.database import Database
    db = Database(tmp_path / "agent.db")
    assert db.query("SELECT * FROM decisions")
    eq = db.query("SELECT * FROM equity WHERE mode='paper'")
    assert eq and all(r["cash_eur"] >= -1e-9 for r in eq)
    assert all(r["is_real"] == 0 for r in db.query("SELECT * FROM orders"))
    pos = db.query("SELECT * FROM positions")
    # paper: 10 € ficticios; cualquier libro no simulado: nunca más de 1 €
    assert all(p["entry_value_eur"] + p["entry_fees_eur"] <= (10.0 if p["mode"] == "paper" else 1.0) + 1e-9
               for p in pos)
    assert (tmp_path / "DASHBOARD.md").exists()


def test_live_without_authorization_never_orders(tmp_path, monkeypatch):
    from trading_agent import agent, broker_connector as bc

    class FakeT212(bc.PaperBroker):
        name, is_real = "trading212", True
        def check_connection(self):
            return {"ok": True, "broker": "trading212-live", "free_cash": 1.0}
        def resolve_ticker(self, isin, cur):
            return "SXR8d_EQ"
        def place_order(self, *a, **k):
            raise AssertionError("¡No debe enviar órdenes sin autorización!")

    trend = make_df(drift=0.0015, vol=0.008, seed=3)
    monkeypatch.setattr(md, "fetch_daily", lambda sym, kp="": (trend, "test"))
    monkeypatch.setattr(md, "eur_per_unit", lambda c: 1.0)
    monkeypatch.setattr(md, "kraken_pair_rules", lambda pairs: {})
    monkeypatch.setattr(agent, "build_broker", lambda s: FakeT212())
    s = Settings()
    s.mode, s.live_authorized, s.data_dir = "live", False, tmp_path
    assert agent.run(s) == 0


def test_universe_covers_all_markets():
    assert {i.asset_class for i in UNIVERSE} >= {"stock", "etf", "crypto", "forex", "commodity"}


def test_real_cap_stays_one_euro():
    from trading_agent.config import capital_for
    assert capital_for("live") == 1.0 and capital_for("demo") == 1.0 and capital_for("paper") == 10.0
    inst = next(i for i in UNIVERSE if i.symbol == "SXR8.DE")
    rm = RiskManager(Settings())
    live = rm.plan_entry(inst, 100.0, 1.0, 2.0, 50.0, 1.0, 0, 0, None, 10.0, 0, capital_for("live"))
    assert live.max_total_outlay_eur <= 1.0 + 1e-9
    paper = rm.plan_entry(inst, 100.0, 1.0, 2.0, 50.0, 10.0, 0, 0, None, 10.0, 0, capital_for("paper"))
    assert 9.0 < paper.max_total_outlay_eur <= 10.0 + 1e-9


def test_research_lab_offline(tmp_path):
    import json
    import numpy as np
    import pandas as pd
    from trading_agent import research_lab as rl

    def fake(sym):
        rng = np.random.default_rng(abs(hash(sym)) % 1000)
        idx = pd.bdate_range("2015-01-01", periods=1500, tz="UTC")
        close = 100 * np.exp(np.cumsum(rng.normal(0.0003, 0.01, len(idx))))
        return pd.DataFrame({"open": close, "high": close * 1.01, "low": close * 0.99,
                             "close": close, "volume": 1e6}, index=idx)

    syms = [(f"A{i}", "stock") for i in range(6)]
    f = rl.run(tmp_path / "lab", symbols=syms, loader=fake)
    assert f["assets_studied"] == 6
    assert set(f["strategies"]) == set(rl.se.STRATEGIES)
    assert (tmp_path / "lab" / "LAB.md").exists()
    # Las estrategias marcadas sin evidencia quedan bloqueadas en el motor
    data = json.loads((tmp_path / "lab" / "findings.json").read_text())
    data["strategies"]["momentum_roc"]["verdict"] = "sin_evidencia"
    (tmp_path / "lab" / "findings.json").write_text(json.dumps(data))
    assert "momentum_roc" in rl.blocked_strategies(tmp_path)
    res = rl.se.evaluate_all(fake("X"), 0.001, blocked={"momentum_roc"})
    assert not [r for r in res if r.strategy == "momentum_roc"][0].qualified


def test_smart_money_offline(tmp_path, monkeypatch):
    import numpy as np
    import pandas as pd
    from trading_agent import smart_money as sm

    class FakeSec:
        def name_to_ticker(self):
            return {sm._norm(n): t for n, t in [("APPLE INC", "AAPL"), ("COCA COLA CO", "KO"),
                                               ("CHEVRON CORP NEW", "CVX"), ("AMERICAN EXPRESS CO", "AXP")]}

        def filings_13f(self, cik):
            return "BERKSHIRE HATHAWAY INC", [{"acc": "a2", "date": "2025-08-14", "report": "2025-06-30"},
                                              {"acc": "a1", "date": "2025-05-15", "report": "2025-03-31"}]

        def holdings(self, cik, acc):
            names = ["APPLE INC", "COCA COLA CO", "AMERICAN EXPRESS CO"] + (["CHEVRON CORP NEW"] if acc == "a2" else [])
            df = pd.DataFrame({"cusip": names, "name": names, "value": np.arange(len(names), 0, -1.0)})
            df["weight"] = df["value"] / df["value"].sum()
            return df

    def loader(t):
        idx = pd.bdate_range("2025-01-01", "2025-12-31", tz="UTC")
        return pd.DataFrame({"close": np.linspace(100, 120 if t != "SPY" else 110, len(idx))}, index=idx)

    monkeypatch.setattr(sm, "INVESTORS", {"Buffett": ("0001067983", "BERKSHIRE"), "Otro": ("1", "NOEXISTE")})
    r = sm.run(tmp_path, client=FakeSec(), loader=loader)
    inv = r["investors"]["Buffett"]
    assert inv["new_buys"] == ["CHEVRON CORP NEW"] and inv["top"][0]["ticker"] == "AAPL"
    assert r["copy_summary"] and r["copy_summary"][0]["copy_total"] > r["copy_summary"][0]["sp500_total"]
    assert any("Otro" in e for e in r["errors"])  # CIK que no coincide: se omite
    assert (tmp_path / "SMART_MONEY.md").exists()


def test_rotation_lab_offline(tmp_path):
    import numpy as np
    import pandas as pd
    from trading_agent import rotation_lab as rl
    rl.RANDOM_RUNS = 10
    idx = pd.bdate_range("2015-01-01", "2020-12-31")
    rng = np.random.default_rng(1)
    syms = [("SPY", "etf")] + [(f"A{i}", "stock") for i in range(8)]
    data = {s: pd.DataFrame({"close": 100 * np.exp(np.cumsum(rng.normal(0.0004, 0.01, len(idx))))}, index=idx)
            for s, _ in syms}
    r = rl.run(tmp_path, symbols=syms, loader=lambda s: data[s])
    assert r["verdict"] in ("con_evidencia", "dudosa", "sin_evidencia")
    assert 0 < r["p_value"] <= 1 and len(r["current_picks"]) <= 3
    assert (tmp_path / "ROTATION.md").exists()


def test_shadow_league(tmp_path):
    import json
    from trading_agent import shadow_league as sl
    (tmp_path / "rotation.json").write_text(json.dumps({"current_picks": ["GLD", "QQQ"]}))
    px = {"SPY": 100.0, "EFA": 50.0, "EEM": 40.0, "GLD": 20.0, "QQQ": 10.0}
    lg = sl.update(tmp_path, price_of=lambda s: px[s], today="2026-01-01")
    assert set(lg["teams"]) == {"spy_mantener", "mundo_mantener", "rotacion_momentum"}
    assert all(t["history"][-1][1] < 10 for t in lg["teams"].values())   # pagó costes
    px["SPY"] = 110.0
    (tmp_path / "rotation.json").write_text(json.dumps({"current_picks": ["SPY"]}))
    lg = sl.update(tmp_path, price_of=lambda s: px[s], today="2026-01-02")
    assert lg["teams"]["spy_mantener"]["history"][-1][1] > 10.9
    assert list(lg["teams"]["rotacion_momentum"]["units"]) == ["SPY"]
    assert sl.update(tmp_path, price_of=lambda s: 1 / 0, today="2026-01-02") is not None  # 1 vez/día
