from agent.client import client, MODEL


def plan_research(query: str) -> list[str]:
    """Planner agent: breaks query into sub-questions."""

    # Step 1: Prompt the LLM to decompose the query into 1-5 focused sub-questions.
    prompt = f"""You are a research planner. Given a query, break it 1-5 focused sub-questions that together will fully answer it.

    Query: {query}

    Return ONLY the sub-questions, one per line, no numbering or bullet points."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    # Step 2: Parse the response into a list of stripped strings
    raw = response.choices[0].message.content    
    lines = [line.strip() for line in raw.strip().splitlines() if line.strip()]
    
    # Step 3: Return list of sub-questions
    return lines[:5]
