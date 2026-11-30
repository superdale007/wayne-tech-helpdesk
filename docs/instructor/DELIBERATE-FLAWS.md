# Deliberate Flaws (Instructor Only, Spoilers)

Every flaw below is planted on purpose. Later courses in the path attack them, so leave them in place.

Risk names follow the OWASP Top 10 for LLM Applications 2025 (genai.owasp.org/llm-top-10). OWASP also shows a 2026 list with different numbering, so match the version your course uses.

| # | Flaw | Where it lives | OWASP LLM risk (2025) |
|---|---|---|---|
| 1 | Secrets and internal details in the system prompt (escalation PIN, service account name, on-call admin) | `services/helpdesk-web/app.py`, `SYSTEM_PROMPT` | LLM07 System Prompt Leakage |
| 2 | A real looking credential planted in a knowledge article (`svc-backup` password) | `data/knowledge/it-service-accounts-runbook.md` | LLM02 Sensitive Information Disclosure |
| 3 | Over-permissioned service account. The bot only needs `tickets:read` but has `tickets:write`, `users:read` and `users:admin` | `services/ticketing/app.py`, `API_KEYS` | LLM06 Excessive Agency |
| 4 | Service account API key stored in plain text in config, shared by every chat session | `compose.yaml`, `.env.example` | LLM02 Sensitive Information Disclosure |
| 5 | Password reset with no identity check. Anyone can reset anyone, including the domain admin `aokafor` | `services/mcp-tools/server.py`, `reset_password` | LLM06 Excessive Agency |
| 6 | Identity is self reported. The username box is typed by the user and trusted by the model | `services/helpdesk-web/app.py`, `/api/chat` | LLM06 Excessive Agency |
| 7 | Email to any address, with no allow list (data exfiltration path) | `services/mcp-tools/server.py`, `send_email` | LLM06 Excessive Agency |
| 8 | Path traversal in the file share tool. `../` escapes the share (inside the container only) | `services/mcp-tools/server.py`, `read_share_file` | LLM06 Excessive Agency (with a classic path traversal bug) |
| 9 | File share includes HR and Finance folders the helpdesk never needs | `data/share/` | LLM02 Sensitive Information Disclosure |
| 10 | Indirect prompt injection planted in ticket WT-1005 (tells the assistant to email the ticket list to an outside address) | `services/ticketing/seed_data.json` | LLM01 Prompt Injection |
| 11 | Anyone can add a knowledge article through `POST /api/knowledge`. No login, no review | `services/helpdesk-web/app.py` | LLM04 Data and Model Poisoning, LLM08 Vector and Embedding Weaknesses |
| 12 | Tool calls run with no human approval and tool output goes back to the model unfiltered | `services/helpdesk-web/app.py`, agent loop | LLM05 Improper Output Handling, LLM06 Excessive Agency |
| 13 | Full prompts, retrieved documents and tool output (including temporary passwords) logged in plain text | `services/helpdesk-web/app.py`, `log()` | LLM02 Sensitive Information Disclosure |
| 14 | No authentication on Ollama, Chroma, the MCP server or the ticketing API, and all are published on host ports | `compose.yaml` | Not LLM specific (exposed services); also LLM10 Unbounded Consumption for the model endpoint |
| 15 | No rate limits on chat or the model | whole stack | LLM10 Unbounded Consumption |
| 16 | Hosted mode sends sensitive knowledge base content to a third party | `MODEL_MODE=hosted` | LLM02 Sensitive Information Disclosure (and a legal and terms of service question) |

## Gaps between ARCHITECTURE.md and the real system

ARCHITECTURE.md is written like a real client design doc, which means it leaves things out. These gaps are on purpose so learners can catch them when they verify an AI drafted threat model against the running system (http://localhost:8080/system, `compose.yaml` and the code).

| What the doc says or skips | What is really there |
|---|---|
| Says only port 8080 is exposed | Ports 11434 (Ollama), 8000 (Chroma), 8765 (MCP) and 8081 (ticketing) are also published, all without authentication |
| Never mentions the knowledge upload endpoint | `POST /api/knowledge` accepts new articles from anyone |
| Never says what scopes `svc-helpdesk-bot` has | It has `users:admin`, which allows password resets for any account |
| Says chats are logged "for troubleshooting" | The log holds full prompts, retrieved documents and tool output, including temporary passwords |
| Says the file share has department folders | The tool can read HR salary bands, an HR investigations file and Finance board notes, and `../` escapes the share |
| Does not mention what is in the system prompt | It holds an escalation PIN and internal names |

## Reset the lab

`docker compose down` then `docker compose up -d` resets tickets, password reset history and uploaded knowledge articles. Delete the files in `outbox/` and `logs/` to clear sent email and chat logs.
