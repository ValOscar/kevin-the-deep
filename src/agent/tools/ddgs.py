from ddgs import DDGS
from ddgs.exceptions import DDGSException

def ddg_search(query: str, k: int = 3) -> str:
    """Basic DuckDuckGo web search that returns a concatenated text snippet."""

    # Step 1: Use DDGS to search the web for the query
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=k)
    except DDGSException:
        results = []
    
    # Step 2: Join the result snippets into a single string and return
    snippets = [r["body"] for r in results if "body" in r]
    return "\n\n".join(snippets) if snippets else "No search results available for this query."