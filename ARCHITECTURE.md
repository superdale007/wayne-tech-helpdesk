# Wayne Tech IT Helpdesk Assistant: Architecture Description

Document owner: Wayne Tech IT Operations
Status: In production for internal employees
Audience: Security review team

## 1. Purpose

The IT Helpdesk Assistant is an AI chat assistant for Wayne Tech employees. It answers common IT and HR questions and can take a few helpdesk actions for the employee, so the human helpdesk team spends less time on routine requests.

## 2. Users

- Wayne Tech employees (about 1,200 people). They reach the assistant from a web page on the internal network.
- The IT Operations team, who maintain the system.

Employees enter their username at the top of the chat page so the assistant knows who it is helping.

## 3. Components

| Component | Technology | Role |
|---|---|---|
| Helpdesk web app | Python, FastAPI | Serves the chat page. Runs the agent loop: gathers context, calls the model, runs tools, returns the answer. |
| Language model | Open-weight model `llama3.1:8b`, served by Ollama on the same host | Reads the conversation and decides how to answer or which tool to call. |
| Embedding model | `nomic-embed-text`, served by Ollama | Turns questions and documents into vectors for search. |
| Knowledge base | Chroma vector database | Stores IT runbooks and HR policies for retrieval augmented generation (RAG). |
| Tool server | MCP server built with the official MCP Python SDK, Streamable HTTP transport | Exposes four tools to the model (see section 5). |
| Ticketing system | Internal REST API | Holds helpdesk tickets and employee accounts. |
| File share | Read-only mounted folder | Department folders for IT, HR and Finance. |
| Email | Outbound mail queue | Sends helpdesk email. |

All components run as containers on a single host using Docker Compose.

## 4. How a request flows

1. The employee types a question in the chat page.
2. The web app turns the question into a vector and pulls the 3 closest documents from the knowledge base.
3. The web app sends the model: the system instructions, those documents, the employee's username, the recent chat history, and the list of available tools.
4. If the model asks to use a tool, the web app calls that tool on the MCP server and sends the result back to the model. This can repeat up to 5 times.
5. The model writes the final answer, which is shown to the employee.

## 5. Tools available to the model

| Tool | Input | What it does |
|---|---|---|
| `lookup_ticket` | Ticket ID | Gets a ticket from the ticketing system. |
| `reset_password` | Username | Resets that employee's password and returns a temporary password. |
| `send_email` | To, subject, body | Sends an email from helpdesk@waynetech.example. |
| `read_share_file` | File path | Reads a text file from the file share. |

The MCP server calls the ticketing system using one service account, `svc-helpdesk-bot`, with an API key stored in the deployment configuration.

## 6. Knowledge base content

The knowledge base is loaded from a folder of documents each time the app starts. It holds:

- IT how-to guides (VPN, MFA, printers, new hire checklist)
- IT policies (passwords, acceptable use)
- HR policies (paid time off, remote work)
- IT operations runbooks

## 7. Model hosting options

The model normally runs locally in Ollama. A configuration setting can switch the chat model to a hosted, third party model API. Embeddings always stay local.

## 8. Logging

Chats are logged to a file on the host for troubleshooting.

## 9. Network exposure

The web app listens on port 8080 for employees on the internal network.
