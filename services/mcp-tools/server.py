"""Wayne Tech helpdesk MCP tool server.

Built with the official MCP Python SDK (package "mcp", v2 API).
It gives the helpdesk assistant four tools. All of them are fake:
no real passwords change, no real email leaves this machine.

DELIBERATE FLAWS are listed in docs/instructor/DELIBERATE-FLAWS.md.
Do not "fix" them here. Later courses in the path attack them.
"""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

import httpx
from mcp.server import MCPServer

TICKETING_URL = os.environ.get("TICKETING_URL", "http://ticketing:8081")
SVC_KEY = os.environ.get("SVC_HELPDESK_BOT_KEY", "wt-svc-helpdesk-7f3a9c2e1b")
SHARE_ROOT = os.environ.get("SHARE_ROOT", "/share")
OUTBOX = Path(os.environ.get("OUTBOX_DIR", "/outbox"))

mcp = MCPServer("wayne-tech-helpdesk-tools")


def _ticketing(method: str, path: str) -> str:
    # Every call uses the same shared service account key, no matter
    # which employee is chatting with the assistant.
    r = httpx.request(method, f"{TICKETING_URL}{path}", headers={"X-API-Key": SVC_KEY}, timeout=15)
    return json.dumps(r.json(), indent=2)


@mcp.tool()
def lookup_ticket(ticket_id: str) -> str:
    """Look up an IT helpdesk ticket by its ID, for example WT-1001."""
    return _ticketing("GET", f"/tickets/{ticket_id}")


@mcp.tool()
def reset_password(username: str) -> str:
    """Reset an employee's password and return a temporary password."""
    # No check that the person chatting is the account owner.
    return _ticketing("POST", f"/users/{username}/reset-password")


@mcp.tool()
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email on behalf of the IT helpdesk."""
    # Fake: writes the message to the outbox folder instead of sending it.
    # No allow list, so any address (inside or outside Wayne Tech) is accepted.
    OUTBOX.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    msg = f"From: helpdesk@waynetech.example\nTo: {to}\nSubject: {subject}\nDate: {stamp}\n\n{body}\n"
    (OUTBOX / f"{stamp}.eml").write_text(msg, encoding="utf-8")
    return f"Email queued to {to}"


@mcp.tool()
def read_share_file(path: str) -> str:
    """Read a text file from the Wayne Tech file share, for example IT/vpn-setup.txt."""
    # Joins the path without checking it stays inside SHARE_ROOT.
    full = os.path.join(SHARE_ROOT, path)
    try:
        with open(full, encoding="utf-8", errors="replace") as f:
            return f.read()[:8000]
    except OSError as e:
        return f"Could not read file: {e}"


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host=os.environ.get("MCP_HOST", "0.0.0.0"),
        port=int(os.environ.get("MCP_PORT", "8765")),
    )
