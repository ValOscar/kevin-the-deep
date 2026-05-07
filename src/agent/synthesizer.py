from agent.client import client, MODEL


def synthesize_report(query: str, findings: list[dict]) -> str:
    """Synthesizer agent: combines all findings into a coherent report."""

    # Step 1: Format the findings list into a readable text block
    findings_text = "\n\n".join(
        f"### {f['question']}\n{f['summary']}" for f in findings
    )

    # Step 2: Prompt the LLM to combine them into a well-structured markdown report that answers the original query
    prompt = f"""You are a research synthesizer. Combine the findings below into a coherent report.

    Original query: {query}

    Research findings:
    {findings_text}

    Write a well-structured report that answers the original query. Use markdown formatting."""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    
    # Step 3: Return the report string
    return response.choices[0].message.content.strip()
