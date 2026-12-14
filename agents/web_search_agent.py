from dotenv import load_dotenv
from ddgs import DDGS

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools import tool

load_dotenv()

@tool
def search_financial_news(query: str) -> str:
    """Search the web and news for recent financial developments."""
    results = []
    try:
        results = DDGS(timeout=10).news(query, max_results=4)
    except Exception:
        pass

    if not results:
        try:
            results = DDGS(timeout=10).text(query, max_results=4)
        except Exception:
            return f"No recent search results found for '{query}'."

    if not results:
        return f"No recent search results found for '{query}'."

    formatted = []
    for r in results:
        formatted.append(
            f"Title: {r.get('title')}\n"
            f"Date: {r.get('date', 'N/A')}\n"
            f"Source: {r.get('source', 'N/A')}\n"
            f"URL: {r.get('url') or r.get('href')}\n"
            f"Summary: {r.get('body')}\n"
        )
    return "\n---\n".join(formatted)

web_search_agent = Agent(
    name="Financial Web Research Agent",
    model=Groq(id="openai/gpt-oss-20b"),
    tool_call_limit=2,
    retries=3,
    delay_between_retries=2,
    exponential_backoff=True,
    description=(
        "You are a financial web research specialist "
        "who searches for recent financial news and market developments."
    ),
    tools=[search_financial_news],
    instructions=[
        "Use search_financial_news with a short, simple query (e.g., 'TCS financial news').",
        "Prioritize reliable and relevant sources.",
        "Include source names, dates, and URLs whenever available.",
        "Never invent news, dates, facts, or URLs.",
        "Clearly distinguish confirmed facts from opinions.",
        "Do not provide personalized investment advice.",
    ],
    markdown=True,
)
