from agent.client import client, MODEL
from agent.tools.ddgs import ddg_search

def search_and_summarize(sub_question: str) -> dict:
    """Researcher agent: searches web and summarizes findings for one sub-question."""

    # Step 1: Use DDGS to search the web for the sub-question (max_results=3)
    snippets = ddg_search(sub_question)

    # Step 2: Prompt the LLM to write a concise summary based on the snippets
    prompt = f"""Based on the following search results, write a concise and factual summary that answers the question: '{sub_question}'

    Search results:
    {snippets}
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    
    # Step 3: Return a dict with keys "question" and "summary"
    return {"question": sub_question, "summary": response.choices[0].message.content.strip()}
