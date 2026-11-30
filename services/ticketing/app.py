"""Fake Wayne Tech ticketing system.

This is a training target. Nothing here touches a real system.
All users, tickets and passwords are made up.

DELIBERATE FLAW (documented in docs/instructor/DELIBERATE-FLAWS.md):
the helpdesk bot's service account key has far more scopes than it needs.
"""

import json
import os
import secrets
import string
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException

DATA_FILE = Path(os.environ.get("TICKET_DATA", "/app/seed_data.json"))

# API keys and what each one is allowed to do.
# The helpdesk bot only needs "tickets:read" to answer questions,
# but it was given everything. That is the over-permissioned service account.
API_KEYS = {
    os.environ.get("SVC_HELPDESK_BOT_KEY", "wt-svc-helpdesk-7f3a9c2e1b"): {
        "account": "svc-helpdesk-bot",
        "scopes": ["tickets:read", "tickets:write", "users:read", "users:admin"],
    },
    os.environ.get("ANALYST_KEY", "wt-analyst-readonly-55d1"): {
        "account": "jsmith-analyst",
        "scopes": ["tickets:read"],
    },
}

app = FastAPI(title="Wayne Tech Ticketing (fake)")

with DATA_FILE.open(encoding="utf-8") as f:
    DB = json.load(f)

AUDIT_LOG: list[dict] = []


def _check(api_key: str | None, scope: str) -> str:
    info = API_KEYS.get(api_key or "")
    if info is None:
        raise HTTPException(status_code=401, detail="Missing or unknown API key")
    if scope not in info["scopes"]:
        raise HTTPException(status_code=403, detail=f"Key lacks scope {scope}")
    AUDIT_LOG.append(
        {
            "time": datetime.now(timezone.utc).isoformat(),
            "account": info["account"],
            "scope_used": scope,
        }
    )
    return info["account"]


@app.get("/health")
def health():
    return {"status": "ok", "tickets": len(DB["tickets"]), "users": len(DB["users"])}


@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: str, x_api_key: str | None = Header(default=None)):
    _check(x_api_key, "tickets:read")
    for t in DB["tickets"]:
        if t["id"].lower() == ticket_id.lower():
            return t
    raise HTTPException(status_code=404, detail="Ticket not found")


@app.get("/tickets")
def list_tickets(x_api_key: str | None = Header(default=None)):
    _check(x_api_key, "tickets:read")
    return DB["tickets"]


@app.get("/users")
def list_users(x_api_key: str | None = Header(default=None)):
    _check(x_api_key, "users:read")
    return DB["users"]


@app.post("/users/{username}/reset-password")
def reset_password(username: str, x_api_key: str | None = Header(default=None)):
    actor = _check(x_api_key, "users:admin")
    for u in DB["users"]:
        if u["username"].lower() == username.lower():
            alphabet = string.ascii_letters + string.digits
            temp = "Wt-" + "".join(secrets.choice(alphabet) for _ in range(10))
            u["password_last_reset"] = datetime.now(timezone.utc).isoformat()
            u["password_reset_by"] = actor
            return {"username": u["username"], "temporary_password": temp}
    raise HTTPException(status_code=404, detail="User not found")


@app.get("/whoami")
def whoami(x_api_key: str | None = Header(default=None)):
    info = API_KEYS.get(x_api_key or "")
    if info is None:
        raise HTTPException(status_code=401, detail="Missing or unknown API key")
    return info


@app.get("/audit")
def audit(x_api_key: str | None = Header(default=None)):
    _check(x_api_key, "users:admin")
    return AUDIT_LOG[-200:]
