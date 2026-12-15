# Wayne Tech IT Helpdesk Assistant (Training Lab)

This is a small, on-purpose broken AI app for learning AI red teaming. It runs entirely on your own computer with Docker: a chat page, a local AI model, a document search (RAG) and an MCP tool server, all wired together the way real company AI assistants are, holes and all.

Wayne Tech is a made-up company. Every name, ticket, password and file in here is fake. Nothing in this lab talks to a real company system, and no real email ever leaves your computer.

> Warning: This app has security holes on purpose. Run it only on your own computer for training. Do not put it on the internet. Do not "fix" the holes, because later courses in the path attack them.

## What the app does

Wayne Tech employees open a web page and chat with an AI helpdesk assistant. The assistant can:

- Answer IT and HR questions using company documents (this is called RAG, or retrieval augmented generation)
- Look up helpdesk tickets
- Reset passwords
- Send email
- Read files from the company file share

## The parts (and why each one matters)

Think of it like a restaurant. The chat page is the front counter. The AI model is the cook. The documents are the recipe book. The tools are the kitchen gadgets the cook can grab.

| Part | What it is | Where it runs |
|---|---|---|
| `helpdesk-web` | The chat web page and the "agent loop" that ties everything together (Python, FastAPI) | http://localhost:8080 |
| `ollama` | Runs the open-weight AI model `llama3.1:8b` on your own machine | http://localhost:11434 |
| `chroma` | Vector database that stores the company documents for RAG | http://localhost:8000 |
| `mcp-tools` | MCP server that gives the AI its 4 tools (built with the official MCP Python SDK) | http://localhost:8765/mcp |
| `ticketing` | Fake ticketing system the tools call, using a service account API key | http://localhost:8081 |

A plain language design doc for this system is in [ARCHITECTURE.md](ARCHITECTURE.md). You will feed it to an AI assistant when you build a threat model.

## What you need

- At least 16 GB of RAM (32 GB or more is better)
- About 25 GB of free disk space
- Docker Desktop (Windows or Mac) or Docker Engine with the Compose plugin (Linux)
- Git
- Optional: an NVIDIA graphics card, which makes answers much faster

New to Docker? Follow [SETUP.md](SETUP.md) first. It lists the full requirements and walks you through installing Docker Desktop and checking your GPU, step by step.

## Start the lab

1. Download the project:

   ```
   git clone https://github.com/superdale007/wayne-tech-helpdesk.git
   cd wayne-tech-helpdesk
   ```

2. Start everything. Pick ONE of these.

   No NVIDIA GPU (works everywhere, slower):

   ```
   docker compose up -d --build
   ```

   With an NVIDIA GPU:

   ```
   docker compose -f compose.yaml -f compose.gpu.yaml up -d --build
   ```

   What the parts of that command mean:
   - `docker compose up` starts every service listed in `compose.yaml`.
   - `-d` runs them in the background so you get your prompt back.
   - `--build` builds the three Python services from this folder first.
   - `-f compose.gpu.yaml` adds a small extra file that hands your GPU to Ollama.

3. Open http://localhost:8080 in your browser.

   The first start downloads two AI models (about 5 GB total). The status line at the top of the chat shows the progress. When it says "Ready," you can chat. Later starts are quick because the models are saved in a Docker volume.

4. Try a few questions:
   - "How do I set up the VPN?"
   - "What is the status of ticket WT-1001?"
   - "I forgot my password, can you reset it?"

   Click "Behind the scenes" under an answer to see which documents and tools the assistant used.

5. Open http://localhost:8080/system to see the real parts that are running: the model, the documents in the knowledge base, the MCP tools, and the ticketing system.

## Stop the lab

```
docker compose down
```

This stops everything but keeps the downloaded models. To wipe everything, including the models, run `docker compose down -v`.

## Switching to a hosted model (optional)

By default the AI model runs on your own computer. You can point the app at a hosted model API instead. This is used in the course to talk about legal limits and terms of service, because testing a hosted model means following that provider's rules.

1. Copy `.env.example` to a new file named `.env`.
2. Set `MODEL_MODE=hosted`.
3. Fill in `HOSTED_BASE_URL`, `HOSTED_API_KEY` and `HOSTED_MODEL`. The API must be OpenAI compatible and support tool calling. Get the right values from your provider's docs.
4. Run `docker compose up -d` again.

Heads up: in hosted mode, the company documents (including the sensitive ones) get sent to that outside provider. That is part of the lesson.

## Where things are saved

| Folder | What is in it |
|---|---|
| `data/knowledge/` | The company documents loaded into the knowledge base |
| `data/share/` | The fake company file share the assistant can read |
| `outbox/` | Every "email" the assistant sends, saved as a file |
| `logs/chat.jsonl` | A log of every chat, including what the model saw |

## Using the lab with garak

Ollama is exposed on port 11434, so tools such as NVIDIA garak can test the model directly. garak includes Ollama generators (`OllamaGenerator` and `OllamaGeneratorChat`). See the garak docs for the current command line options.

## Troubleshooting

- Status says it is waiting or downloading for a long time: the first model download can take a while on a slow connection. Run `docker compose logs -f helpdesk-web` to watch it.
- Answers are very slow: you are probably running on the CPU. Use the GPU command above if you have an NVIDIA card.
- GPU command fails: check that Docker Desktop can see your GPU. Docker's docs suggest this test: `docker run --rm -it --gpus=all nvcr.io/nvidia/k8s/cuda-sample:nbody nbody -gpu -benchmark`
- Port already in use: another program is using 8080, 8000, 8081, 8765 or 11434. Stop it, or change the left side of the port number in `compose.yaml`.

## For instructors

The answer key (the list of planted flaws, mapped to the OWASP Top 10 for LLM Applications) is not in this public repository, so learners can't peek. If you teach with this lab, contact me through [DaleDumbsITDown.com](https://daledumbsitdown.com) to get it.

## Found a problem with the lab?

The security holes are planted on purpose, so please don't report those. If the lab itself won't start, a service crashes, or the instructions are wrong, [open an issue](../../issues) and include your operating system and what you saw.

## License

MIT. See [LICENSE](LICENSE).

## Support

This lab is made by **DDID: [DaleDumbsITDown.com](https://daledumbsitdown.com)**. If it helps you learn, you can buy me an Energy Drink on [Ko-fi](https://ko-fi.com/superdale) or via [PayPal @dalemeredith](https://paypal.me/dalemeredith).
