# Import the required libraries
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

# Load API key from the .env file
load_dotenv()

# Create the Financial AI Agent
financial_agent = Agent(
    name="Financial Research Agent",
    model=Groq(id="openai/gpt-oss-20b"),
    tool_call_limit=3,
    retries=2,
    delay_between_retries=2,
    description=(
        "You are a financial research assistant "
        "specialized in stock market analysis."
    ),
    tools=[
        YFinanceTools(
            enable_stock_price=True,
            enable_company_info=True,
            enable_stock_fundamentals=True,
            enable_analyst_recommendations=True,
            enable_company_news=False,
            enable_historical_prices=False,
        )
    ],
    instructions=[
        "Use financial tools to retrieve current market information.",
        "Never invent stock prices or financial metrics.",
        "Clearly distinguish retrieved facts from your analysis.",
        "Use tables to present financial information.",
        "Mention when data is unavailable.",
        "Include relevant dates and data limitations.",
        "Do not provide personalized investment advice.",
    ],
    markdown=True,
)

# Run the Financial AI Agent
if __name__ == "__main__":
    financial_agent.print_response(
        "Give me a financial overview of NVIDIA (NVDA). "
        "Include its current stock price, company information, "
        "key financial fundamentals, and recent analyst recommendations.",
        stream=False,
    )
