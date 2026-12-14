"""Alertas gratuitas al móvil.

* GitHub Issues (por defecto en GitHub Actions): la app móvil de GitHub
  envía notificación push cuando el agente abre/comenta una incidencia.
* Telegram (opcional): si existen TELEGRAM_BOT_TOKEN y TELEGRAM_CHAT_ID.

Se deduplican para no enviar la misma alerta más de una vez al día.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone

import requests

from .database import Database

log = logging.getLogger(__name__)
ISSUE_TITLE = "🤖 Agente de trading: avisos"


class Alerts:
    def __init__(self, settings, db: Database):
        self.s, self.db = settings, db
        self.sent: list[str] = []

    def _dedup(self, key: str) -> bool:
        day = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        k = f"alert:{key}:{day}"
        if self.db.get(k):
            return False
        self.db.set(k, True)
        return True

    def send(self, title: str, body: str, key: str | None = None) -> None:
        if key and not self._dedup(key):
            return
        text = f"**{title}**\n\n{body}"
        self.sent.append(text)
        for fn in (self._github, self._telegram):
            try:
                fn(title, text)
            except Exception as exc:  # noqa: BLE001 - una alerta fallida no debe parar el agente
                log.warning("alerta fallida: %s", exc)

    def _github(self, title: str, text: str) -> None:
        if not (self.s.github_token and self.s.github_repo):
            return
        api = f"https://api.github.com/repos/{self.s.github_repo}"
        h = {"Authorization": f"Bearer {self.s.github_token}", "Accept": "application/vnd.github+json"}
        num = self.db.get("alerts_issue_number")
        if not num:
            r = requests.post(f"{api}/issues", headers=h, timeout=20,
                              json={"title": ISSUE_TITLE, "body": "Avisos automáticos del agente de trading.",
                                    "labels": []})
            r.raise_for_status()
            num = r.json()["number"]
            self.db.set("alerts_issue_number", num)
        requests.post(f"{api}/issues/{num}/comments", headers=h, timeout=20, json={"body": text}).raise_for_status()

    def _telegram(self, title: str, text: str) -> None:
        if not (self.s.telegram_token and self.s.telegram_chat):
            return
        requests.post(f"https://api.telegram.org/bot{self.s.telegram_token}/sendMessage", timeout=20,
                      json={"chat_id": self.s.telegram_chat, "text": text.replace("**", "")}).raise_for_status()

    # -- atajos -------------------------------------------------------------------
    def trade(self, order: dict, qty: float, px_eur: float, fees: float, ctx: dict) -> None:
        tag = "REAL" if order["is_real"] else f"SIMULADA ({order['mode']})"
        body = (f"Operación {tag}: {order['side'].upper()} {qty:.6f} × {order['symbol']} "
                f"a {px_eur:.4f} € — importe {qty * px_eur:.4f} €, costes {fees:.4f} €")
        if "pnl_eur" in ctx:
            body += f", resultado {ctx['pnl_eur']:+.4f} €"
        # Las simuladas no generan notificación (evita ruido); las reales siempre.
        if order["is_real"]:
            self.send("Operación ejecutada", body)
        else:
            self.sent.append(body)

    def error(self, component: str, message: str) -> None:
        self.send(f"Error en {component}", message, key=f"err:{component}:{message[:60]}")
