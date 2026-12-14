# Financial AI Research Assistant

An AI-powered financial research application built with **Python, Agno, Groq, Streamlit, and Plotly**. It combines specialized AI agents, financial market data, and web search to generate structured company research reports through an interactive dashboard.

## Project Overview

The Financial AI Research Assistant helps users explore company financial information and generate AI-assisted research reports from a company name or stock ticker.

The application brings together two main capabilities:

- **Financial Dashboard:** Retrieves company information and historical stock prices, displays key financial metrics, and visualizes price trends.
- **AI Research Assistant:** Coordinates specialized AI agents to analyze financial information and gather relevant web information to produce a structured research report.

## Key Features

### 1. Multi-Agent AI Research

- Financial Agent retrieves company and stock information using Yahoo Finance.
- Web Search Agent searches for relevant information and financial news using DuckDuckGo.
- Team Coordinator combines the specialist agents and coordinates the research process.
- Groq-powered language models generate the research response.

### 2. Interactive Financial Dashboard

- Company and stock ticker input.
- Historical stock price visualization using Plotly.
- Selectable historical periods, from one month to five years.
- Key financial metrics:
  - Current Stock Price
  - Market Capitalization
  - Trailing P/E Ratio
  - 52-Week High and Low

### 3. AI-Generated Research Reports

- Enter a company and a custom research question.
- Run coordinated research using the AI agent team.
- View the generated report directly in Streamlit.
- Receive financial and web-search information in one research workflow.

### 4. Error Handling

- Handles unavailable financial data.
- Includes error handling for web searches.
- Provides feedback when data or AI services are unavailable.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| AI Agent Framework | Agno |
| LLM Provider | Groq |
| LLM Model | openai/gpt-oss-20b |
| Financial Data | yfinance |
| Web Search | DuckDuckGo Search (DDGS) |
| Frontend | Streamlit |
| Data Visualization | Plotly |
| Environment Management | python-dotenv |
| Version Control | Git and GitHub |

## System Architecture

The application consists of three AI agents working together.

```mermaid
flowchart TD
    A[User] --> B[Streamlit Application]
    B --> C[Financial Dashboard]
    B --> D[AI Research Request]

    C --> E[Yahoo Finance - yfinance]
    E --> F[Financial Metrics and Plotly Chart]

    D --> G[Agno Team Coordinator]
    G --> H[Financial Agent]
    G --> I[Web Search Agent]

    H --> J[Yahoo Finance Tools]
    I --> K[DuckDuckGo Search]

    J --> L[Research Information]
    K --> L
    L --> M[Groq LLM]
    M --> N[Structured AI Research Report]
    N --> B
```

## Project Structure

```text
financial-ai-research-assistant/
│
├── agents/
│   ├── financial_agent.py
│   ├── web_search_agent.py
│   └── team_agent.py
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── Screenshot files
```

### Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Financial Agent | Retrieves financial information using Yahoo Finance tools. |
| Web Search Agent | Searches the web for relevant financial information and news. |
| Team Coordinator | Coordinates the specialist agents and combines their research. |

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/Pavani-papisetty/financial-ai-research-assistant.git
```

```bash
cd financial-ai-research-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace the placeholder with your own API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Application Workflow

1. Launch the Streamlit application.
2. Enter a company name or stock ticker.
3. Explore the financial dashboard and historical price chart.
4. Enter a custom research question.
5. Start the AI research process.
6. The Agno team coordinates the financial and web search agents.
7. Review the generated research report.

## Learning Outcomes

Through this project, I gained practical experience in:

- Building multi-agent AI applications.
- Coordinating specialized agents using Agno.
- Integrating Groq-hosted language models.
- Retrieving financial information using Yahoo Finance.
- Implementing web search tools for AI agents.
- Developing interactive applications with Streamlit.
- Creating financial visualizations using Plotly.
- Managing API credentials and environment variables.
- Handling external API errors and data availability issues.
- Using Git and GitHub for version control.

## Limitations

- Financial data availability depends on Yahoo Finance and may be delayed, incomplete, or unavailable.
- Web search results depend on the availability and quality of external sources.
- AI-generated reports may contain inaccurate or incomplete information.
- Groq API usage is subject to model availability and account rate limits.
- This is an educational research project, not a production financial advisory platform.

## Disclaimer

This application is developed for educational and informational purposes only. It does not provide personalized investment advice, guaranteed returns, or recommendations to buy or sell financial securities. Always verify financial information using reliable sources before making financial decisions.

## Author

**Pavani Papisetty**

- GitHub: https://github.com/Pavani-papisetty
- LinkedIn: https://linkedin.com/in/pavani-papisetty-ba90092bb

---

If you find this project interesting, feel free to explore the repository!
