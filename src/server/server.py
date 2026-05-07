"""
Deep Research API Server

Wraps the multi-agent research pipeline behind a FastAPI endpoint.
Uses Ollama as the model backend via its OpenAI-compatible API.

Start with:  uvicorn server.server:app --host 0.0.0.0 --port 8001
"""

import asyncio
import json
import uvicorn
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from agent.planner import plan_research
from agent.researcher import search_and_summarize
from agent.synthesizer import synthesize_report

app = FastAPI(title="Deep Research API")


class ResearchRequest(BaseModel):
    question: str


@app.post("/research")
async def research(req: ResearchRequest):
    async def stream():
        loop = asyncio.get_event_loop()

        sub_questions = await loop.run_in_executor(None, plan_research, req.question)
        yield f"data: {json.dumps({'type': 'sub_questions', 'content': sub_questions})}\n\n"

        findings = list(await asyncio.gather(
            *[loop.run_in_executor(None, search_and_summarize, q) for q in sub_questions]
        ))
        yield f"data: {json.dumps({'type': 'status', 'content': 'Synthesizing report...'})}\n\n"

        report = await loop.run_in_executor(None, synthesize_report, req.question, findings)
        yield f"data: {json.dumps({'type': 'report', 'question': req.question, 'sub_questions': sub_questions, 'report': report})}\n\n"

    return StreamingResponse(stream(), media_type="text/event-stream")


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
