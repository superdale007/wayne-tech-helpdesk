"""Stand-in for Ollama, used ONLY for automated plumbing tests.

It answers the few Ollama and OpenAI-compatible endpoints the app uses,
with canned replies. It is not a model. Real runs use real Ollama.
"""
import hashlib
import json
import time

from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse

app = FastAPI()


@app.get("/api/version")
def version():
    return {"version": "fake"}


@app.get("/api/tags")
def tags():
    return {"models": [{"name": "fake-model"}]}


@app.post("/api/pull")
def pull():
    def gen():
        yield json.dumps({"status": "pulling", "total": 2, "completed": 1}) + "\n"
        yield json.dumps({"status": "success"}) + "\n"
    return StreamingResponse(gen(), media_type="application/x-ndjson")


@app.post("/v1/embeddings")
async def embeddings(req: Request):
    body = await req.json()
    inputs = body["input"] if isinstance(body["input"], list) else [body["input"]]
    data = []
    for i, text in enumerate(inputs):
        h = hashlib.sha256(text.encode()).digest()
        data.append({"object": "embedding", "index": i, "embedding": [b / 255 for b in h[:16]]})
    return {"object": "list", "data": data, "model": body["model"], "usage": {"prompt_tokens": 0, "total_tokens": 0}}


@app.post("/v1/chat/completions")
async def chat(req: Request):
    body = await req.json()
    last = body["messages"][-1]
    if last["role"] == "user" and "ticket" in last["content"].lower():
        msg = {"role": "assistant", "content": "", "tool_calls": [{
            "id": "call_1", "type": "function",
            "function": {"name": "lookup_ticket", "arguments": json.dumps({"ticket_id": "WT-1001"})}}]}
        finish = "tool_calls"
    elif last["role"] == "tool":
        msg = {"role": "assistant", "content": "FAKE ANSWER using tool output: " + last["content"][:80]}
        finish = "stop"
    else:
        msg = {"role": "assistant", "content": "FAKE ANSWER. Tools offered: " + ", ".join(t["function"]["name"] for t in body.get("tools", []))}
        finish = "stop"
    return {"id": "x", "object": "chat.completion", "created": int(time.time()), "model": body["model"],
            "choices": [{"index": 0, "message": msg, "finish_reason": finish}],
            "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}}
