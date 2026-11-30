# Plumbing test

`compose.test.yaml` swaps the real Ollama for a tiny stand-in (`fake-ollama/`) that returns canned replies. It checks that the web app, Chroma, the MCP server and the ticketing API all talk to each other. It does not test the AI model.

```
docker compose -f compose.yaml -f tests/compose.test.yaml up -d --build
```
