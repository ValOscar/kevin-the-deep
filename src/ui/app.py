"""
Deep Research Chat UI

A Chainlit app that provides a chat interface for the deep research API.

Run:  chainlit run app.py --port 8501
"""

import json
import chainlit as cl
import httpx

API_URL = "http://localhost:8001/research"


@cl.on_message
async def on_message(message: cl.Message):
    msg = cl.Message(content="Planning research...")
    await msg.send()

    async with httpx.AsyncClient(timeout=None) as client:
        async with client.stream("POST", API_URL, json={"question": message.content}) as resp:
            async for line in resp.aiter_lines():
                if not line.startswith("data: "):
                    continue
                event = json.loads(line[6:])

                if event["type"] == "sub_questions":
                    sub_q_list = "\n".join(f"- {sq}" for sq in event["content"])
                    msg.content = f"**Research Plan:**\n{sub_q_list}\n\n_Searching and summarizing..._"
                    await msg.update()
                elif event["type"] == "status":
                    msg.content = msg.content.replace("_Searching and summarizing..._", f"_{event['content']}_")
                    await msg.update()
                elif event["type"] == "report":
                    sub_q_list = "\n".join(f"- {sq}" for sq in event["sub_questions"])
                    msg.content = f"**Research Plan:**\n{sub_q_list}\n\n---\n\n{event['report']}"
                    await msg.update()
