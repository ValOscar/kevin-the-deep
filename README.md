# Deep Research Agent

A multi-agent research application that answers complex questions by searching the web and synthesizing findings into a structured report — running entirely on a local LLM via Ollama.

## How it works

Each query goes through a three-stage pipeline:

1. **Planner** — breaks the question into 1–5 focused sub-questions
2. **Researcher** — searches the web (DuckDuckGo) and summarizes findings for each sub-question in parallel
3. **Synthesizer** — combines all findings into a coherent markdown report

## Architecture

```
┌─────────────┐     HTTP/SSE      ┌──────────────────┐     OpenAI API    ┌────────────┐
│  Chainlit   │ ───────────────▶  │  FastAPI server  │ ────────────────▶ │   Ollama   │
│  (UI :8501) │ ◀───────────────  │      (:8001)     │ ◀──────────────── │  (:11434)  │
└─────────────┘                   └──────────────────┘                   └────────────┘
                                           │
                                  ┌────────┴────────┐
                             ┌────┴────┐       ┌────┴──────┐
                             │ planner │  ...  │synthesizer│
                             └────┬────┘       └────┬──────┘
                                  └──── researcher ──┘
                                      (parallel)
```

The FastAPI server streams progress back to the UI using Server-Sent Events (SSE), so the research plan and status updates appear in the chat as they happen rather than all at once at the end.

## Project structure

```
src/
├── agent/
│   ├── client.py        # Shared OpenAI client pointed at Ollama
│   ├── planner.py       # Planner agent
│   ├── researcher.py    # Researcher agent
│   ├── synthesizer.py   # Synthesizer agent
│   ├── orchestrator.py  # Orchestrator (wires the three agents together)
│   └── tools/
│       └── ddgs.py      # DuckDuckGo search tool
├── server/
│   └── server.py        # FastAPI application
└── ui/
    ├── app.py           # Chainlit chat interface
    └── chainlit.md      # Welcome screen
```

## Requirements

- [Ollama](https://ollama.com) installed and running
- Python 3.11+

## Setup

```bash
# Install dependencies
pip install -e .

# Pull the model
ollama pull qwen2.5:3b-instruct
```

## Running

Open three terminals and start each component:

```bash
make ollama   # start Ollama and pull the model
make server   # start the FastAPI server on :8001
make ui       # start the Chainlit UI on :8501
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

## Model

The default model is `qwen2.5:3b-instruct`, configured in `src/agent/client.py`. Any model available in Ollama can be used by updating the `MODEL` constant there.
