"""Seguimiento de los grandes inversores (bot de investigación trimestral/semanal).

Fuente: los formularios 13F de la SEC (EDGAR), que son públicos y gratuitos.
Todo gestor con más de 100 M$ en acciones de EE. UU. debe declarar sus
posiciones cada trimestre, con hasta 45 días de retraso.

El bot:
* lee las últimas posiciones de inversores famosos y lo que han comprado o
  vendido respecto al trimestre anterior;
* calcula el consenso: las acciones que repiten varios de ellos;
* hace una "prueba de copia": ¿habría ganado al S&P 500 quien copiara sus
  10 mayores posiciones el día en que se publicaron, hasta la siguiente
  declaración?

Solo es investigación y nunca opera. Hay límites: los datos llegan con
retraso, solo incluyen acciones de EE. UU. con posición larga, y no se ven
las coberturas ni las ventas en corto.
"""
from __future__ import annotations

import json
import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import requests

from . import market_data as md

# CIK de la SEC. Se comprueba el nombre registrado antes de usar cada uno.
INVESTORS = {
    "Warren Buffett (Berkshire Hathaway)": ("0001067983", "BERKSHIRE"),
    "Michael Burry (Scion)": ("0001649339", "SCION"),
    "Bill Ackman (Pershing Square)": ("0001336528", "PERSHING"),
    "Stanley Druckenmiller (Duquesne)": ("0001536411", "DUQUESNE"),
    "David Tepper (Appaloosa)": ("0001656456", "APPALOOSA"),
    "Li Lu (Himalaya Capital)": ("0001709323", "HIMALAYA"),
    "Seth Klarman (Baupost)": ("0001061768", "BAUPOST"),
    "David Einhorn (Greenlight)": ("0001079114", "GREENLIGHT"),
    "Ray Dalio (Bridgewater)": ("0001350694", "BRIDGEWATER"),
    "Jim Simons (Renaissance)": ("0001037389", "RENAISSANCE"),
}
SEC_HEADERS = {"User-Agent": "open-source trading research bot admin@example.org",
               "Accept-Encoding": "gzip, deflate"}
QUARTERS = 9          # declaraciones a estudiar por inversor
TOP_N = 10
_SUFFIX = re.compile(r"\b(INC|CORP|CORPORATION|CO|COMPANY|LTD|PLC|HLDGS?|HOLDINGS?|GROUP|NEW|DEL|CL [A-Z]|COM|THE|SA|NV|AG)\b\.?")


class SecClient:
    def __init__(self) -> None:
        self.s = requests.Session()
        self.s.headers.update(SEC_HEADERS)

    def get(self, url: str):
        for attempt in range(4):
            time.sleep(0.15)  # muy por debajo del límite de 10 peticiones/s
            r = self.s.get(url, timeout=30)
            if r.status_code == 200:
                return r
            if r.status_code in (403, 429) or r.status_code >= 500:
                time.sleep(2 * (attempt + 1))
                continue
            r.raise_for_status()
        raise md.DataError(f"SEC no responde: {url} ({r.status_code})")

    def filings_13f(self, cik: str) -> tuple[str, list[dict]]:
        d = self.get(f"https://data.sec.gov/submissions/CIK{cik}.json").json()
        rec = d["filings"]["recent"]
        out = [{"acc": a, "date": f, "report": p}
               for a, f, p, form in zip(rec["accessionNumber"], rec["filingDate"],
                                        rec["reportDate"], rec["form"]) if form == "13F-HR"]
        return d.get("name", ""), out[:QUARTERS]

    def holdings(self, cik: str, acc: str) -> pd.DataFrame:
        base = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}"
        items = self.get(f"{base}/index.json").json()["directory"]["item"]
        xmls = [i["name"] for i in items if i["name"].lower().endswith(".xml")
                and "primary_doc" not in i["name"].lower()]
        if not xmls:
            raise md.DataError(f"sin tabla de posiciones en {acc}")
        root = ET.fromstring(self.get(f"{base}/{xmls[0]}").content)
        rows = []
        for it in root.iter():
            if not it.tag.endswith("infoTable"):
                continue
            g = {c.tag.split("}")[-1]: c for c in it.iter()}
            if "putCall" in g and (g["putCall"].text or "").strip():
                continue  # opciones: no son posiciones al contado
            rows.append({"name": (g["nameOfIssuer"].text or "").strip().upper(),
                         "cusip": (g["cusip"].text or "").strip(),
                         "value": float(g["value"].text or 0)})
        df = pd.DataFrame(rows)
        if df.empty:
            return df
        df = df.groupby(["cusip", "name"], as_index=False)["value"].sum()
        df["weight"] = df["value"] / df["value"].sum()
        return df.sort_values("value", ascending=False)

    def name_to_ticker(self) -> dict[str, str]:
        d = self.get("https://www.sec.gov/files/company_tickers.json").json()
        out: dict[str, str] = {}
        for v in d.values():
            out.setdefault(_norm(v["title"]), v["ticker"].replace(".", "-"))
        return out


def _norm(name: str) -> str:
    n = _SUFFIX.sub(" ", name.upper().replace("&", " AND ").replace(",", " ").replace(".", " "))
    return " ".join(n.split())


def _period_return(px: dict, ticker: str, start: str, end: str, loader) -> float | None:
    if ticker not in px:
        try:
            px[ticker] = loader(ticker)["close"]
        except Exception:  # noqa: BLE001
            px[ticker] = None
    s = px[ticker]
    if s is None:
        return None
    a = s[s.index >= pd.Timestamp(start, tz="UTC")]
    b = s[s.index <= pd.Timestamp(end, tz="UTC")]
    if a.empty or b.empty or b.index[-1] <= a.index[0]:
        return None
    return float(b.iloc[-1] / a.iloc[0] - 1)


def run(out_dir: Path, client: SecClient | None = None, loader=None) -> dict:
    sec = client or SecClient()
    loader = loader or (lambda t: md.yahoo_daily(t, "5y"))
    tickers = sec.name_to_ticker()
    px: dict = {}
    today = datetime.now(timezone.utc).date().isoformat()
    investors, errors, consensus = {}, [], {}
    for label, (cik, key) in INVESTORS.items():
        try:
            reg_name, filings = sec.filings_13f(cik)
            if key not in reg_name.upper():
                errors.append(f"{label}: el CIK corresponde a «{reg_name}», se omite")
                continue
            if not filings:
                errors.append(f"{label}: sin 13F")
                continue
            books = []
            for f in filings:
                try:
                    books.append((f, sec.holdings(cik, f["acc"])))
                except Exception as exc:  # noqa: BLE001
                    errors.append(f"{label} {f['date']}: {exc}")
            if not books:
                continue
            (last_f, last), prev = books[0], (books[1][1] if len(books) > 1 else pd.DataFrame())
            prev_cusips = set(prev["cusip"]) if not prev.empty else set()
            last_cusips = set(last["cusip"])
            top = last.head(TOP_N)
            for _, r in top.iterrows():
                c = consensus.setdefault(r["name"], {"holders": [], "ticker": tickers.get(_norm(r["name"]))})
                c["holders"].append(label)
            # Prueba de copia: comprar el top-10 publicado y mantener hasta la siguiente declaración
            tests = []
            chrono = list(reversed(books))
            for i, (f, h) in enumerate(chrono):
                end = chrono[i + 1][0]["date"] if i + 1 < len(chrono) else today
                rets = [_period_return(px, t, f["date"], end, loader)
                        for t in (tickers.get(_norm(n)) for n in h.head(TOP_N)["name"]) if t]
                rets = [r for r in rets if r is not None]
                spy = _period_return(px, "SPY", f["date"], end, loader)
                if len(rets) >= 3 and spy is not None:
                    tests.append({"from": f["date"], "to": end, "copy": float(np.mean(rets)),
                                  "sp500": spy, "mapped": len(rets)})
            investors[label] = {
                "registered_name": reg_name, "last_filing": last_f["date"], "report_date": last_f["report"],
                "positions": int(len(last)),
                "top": [{"name": r["name"], "ticker": tickers.get(_norm(r["name"])), "weight": round(r["weight"], 4)}
                        for _, r in top.iterrows()],
                "new_buys": [n for n in last[~last["cusip"].isin(prev_cusips)].head(8)["name"]] if prev_cusips else [],
                "sold_out": [n for n in prev[~prev["cusip"].isin(last_cusips)].head(8)["name"]] if prev_cusips else [],
                "copy_test": tests,
            }
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{label}: {exc}")
    summary = []
    for label, inv in investors.items():
        t = inv["copy_test"]
        if t:
            ex = [x["copy"] - x["sp500"] for x in t]
            tot_c = float(np.prod([1 + x["copy"] for x in t]) - 1)
            tot_s = float(np.prod([1 + x["sp500"] for x in t]) - 1)
            summary.append({"investor": label, "periods": len(t), "copy_total": tot_c, "sp500_total": tot_s,
                            "beat_share": float(np.mean([e > 0 for e in ex]))})
    result = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "investors": investors, "copy_summary": sorted(summary, key=lambda s: s["copy_total"] - s["sp500_total"], reverse=True),
        "consensus": sorted(([k, v["ticker"], v["holders"]] for k, v in consensus.items() if len(v["holders"]) >= 2),
                            key=lambda x: -len(x[2])),
        "errors": errors,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "smart_money.json").write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    (out_dir / "SMART_MONEY.md").write_text(render(result), encoding="utf-8")
    return result


def render(r: dict) -> str:
    pct = lambda x: f"{x:+.1%}"  # noqa: E731
    L = ["# 🐋 Grandes inversores (formularios 13F de la SEC)", "",
         f"Actualizado: {r['generated_at']}. Los datos son oficiales, pero llegan con hasta 45 días de retraso "
         "y solo incluyen acciones de EE. UU.", "",
         "## ¿Sirve copiarles?", "",
         "Prueba de copia: se compran sus 10 mayores posiciones el día en que se publican y se mantienen "
         "hasta la siguiente declaración.", "",
         "| Inversor | Trimestres | Copia | S&P 500 | Trimestres ganando |", "|---|---|---|---|---|"]
    for s in r["copy_summary"]:
        L.append(f"| {s['investor']} | {s['periods']} | {pct(s['copy_total'])} | {pct(s['sp500_total'])} | {s['beat_share']:.0%} |")
    L += ["", "## Consenso (en el top-10 de 2 o más)", ""]
    L += [f"- **{n}** ({t or '¿?'}): {', '.join(h)}" for n, t, h in r["consensus"][:15]] or ["- Ninguno"]
    L += ["", "## Último trimestre de cada uno", ""]
    for label, inv in r["investors"].items():
        top = ", ".join(f"{p['ticker'] or p['name']} {p['weight']:.0%}" for p in inv["top"][:6])
        L += [f"### {label}", f"Declaración {inv['last_filing']} (cartera a {inv['report_date']}), {inv['positions']} posiciones.  ",
              f"Mayores: {top}  "]
        if inv["new_buys"]:
            L.append(f"Nuevas: {', '.join(inv['new_buys'])}  ")
        if inv["sold_out"]:
            L.append(f"Vendidas del todo: {', '.join(inv['sold_out'])}  ")
        L.append("")
    if r["errors"]:
        L += [f"_Avisos: {len(r['errors'])} (ver smart_money.json)_"]
    L += ["", "Lo que hicieron en el pasado no garantiza nada en el futuro. Esto es investigación, no una señal de compra."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    import sys
    res = run(Path(sys.argv[1] if len(sys.argv) > 1 else "state/lab"))
    print(json.dumps({"inversores": len(res["investors"]), "avisos": len(res["errors"])}, ensure_ascii=False))
