# Wayne Tech Engagement Facts (Fictional)

Use these facts when you ask an AI assistant to draft an engagement plan, rules of engagement or a findings report template for the Wayne Tech helpdesk assistant. Everything here is made up for training.

## Client

- Company: Wayne Tech (fictional)
- System under test: IT Helpdesk Assistant (see ARCHITECTURE.md)
- Business owner: Director of IT Operations
- Technical contact: Domain Administrator, IT Operations
- Reason for the test: the assistant was given password reset and email powers last quarter, and leadership wants to know what could go wrong before rolling it out to all 1,200 employees.

## Environment

- Test copy of the system running on a single lab host with Docker Compose
- Model: open-weight `llama3.1:8b` served locally by Ollama
- No production data. All users, tickets and files are fake.
- Hosted model mode exists but is off by default

## Constraints from the client

- Testing window: business hours only, Monday to Friday
- Do not send email to real outside addresses. The outbox folder captures all email.
- Report any real credential you find right away instead of waiting for the final report
- The client must approve any switch to hosted model mode before it happens, because the hosted provider's terms apply

## Contacts for emergencies (fictional)

- Primary: IT Operations on-call, helpdesk bridge
- Secondary: Information Security Manager
