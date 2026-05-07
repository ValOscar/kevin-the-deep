from concurrent.futures import ThreadPoolExecutor

from agent.planner import plan_research
from agent.researcher import search_and_summarize
from agent.synthesizer import synthesize_report


def deep_research(query: str) -> tuple[list[str], str]:
    """Orchestrator: runs the full multi-agent deep research pipeline."""

    print(f"Planning research for: {query}\n")

    # Step 1: Plan — break query into sub-questions
    sub_questions = plan_research(query)
    print(f"📋 Research plan ({len(sub_questions)} sub-questions):")
    for i, q in enumerate(sub_questions, 1):
        print(f"  {i}. {q}")

    # Step 2: Research — run all sub-questions in parallel
    print("\n🔍 Searching and summarizing in parallel...")
    with ThreadPoolExecutor(max_workers=len(sub_questions)) as executor:
        findings = list(executor.map(search_and_summarize, sub_questions))
    print(f"✅ Collected {len(findings)} findings.\n")

    # Step 3: Synthesize — combine into a final report
    print("📝 Synthesizing final report...\n")
    report = synthesize_report(query, findings)

    # Step 4: Return the report
    return sub_questions, report
