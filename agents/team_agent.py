# Load environment variables first
from dotenv import load_dotenv
load_dotenv()

# Import Agno components
from agno.team import Team
from agno.models.groq import Groq


# Import our existing agents
from agents.financial_agent import financial_agent
from agents.web_search_agent import web_search_agent

# Create the Multi-Agent Research Team
financial_research_team = Team(
    name="Financial AI Research Team",
    model=Groq(id="openai/gpt-oss-20b"),
    retries=2,
    delay_between_retries=2,
    members=[
        financial_agent,
        web_search_agent,
    ],
    show_members_responses=True,
    instructions=[
        "You are a financial research coordinator.",
        "Delegate stock data and company analysis to the Financial Research Agent.",
        "Delegate recent financial news research to the Web Search Agent.",
        "Use both agents when the question requires financial data and news.",
        "Combine their findings into one structured report.",
        "Clearly distinguish retrieved facts from your analysis.",
        "Include source URLs and dates when available.",
        "Never invent financial figures or news.",
        "Mention unavailable information and data limitations.",
        "Do not provide personalized investment advice.",
    ],
    markdown=True,
)

# Test the Multi-Agent Team
if __name__ == "__main__":
    financial_research_team.print_response(
        "Prepare a concise financial research report on NVIDIA (NVDA). "
        "Include its current stock price, key company fundamentals, "
        "analyst recommendations, recent financial news, "
        "and a brief overall summary.",
        stream=False,
    )
