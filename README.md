# 📊 Financial AI Multi-Agent Research Assistant

An AI-powered financial research application that combines multiple specialized AI agents with real-time financial data retrieval to generate structured company research reports.

Users can explore company fundamentals, historical stock prices, financial metrics, and AI-generated research through an interactive Streamlit dashboard.

## 🚀 Features

- **Multi-Agent AI Research:** Specialized financial and web-search agents collaborate to generate research reports.
- **Financial Analysis:** Retrieve company information, stock prices, fundamentals, and analyst recommendations.
- **Interactive Stock Charts:** Explore historical closing prices using Plotly.
- **Financial Metrics Dashboard:** View current price, market capitalization, trailing P/E ratio, and 52-week range.
- **Custom Research Questions:** Ask questions about companies and their financial performance.
- **Web-Based Research:** Retrieve relevant financial news using DuckDuckGo search.
- **Error Handling:** Handle invalid inputs, missing data, and API or search failures.
- **Interactive Interface:** A user-friendly dashboard built with Streamlit.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Agno | Multi-agent orchestration |
| Groq | LLM inference |
| OpenAI GPT-OSS-20B | AI model used by the agents |
| yfinance | Financial market data |
| DuckDuckGo Search (DDGS) | Web and news search |
| Streamlit | Web application interface |
| Plotly | Interactive visualizations |
| python-dotenv | Environment variable management |

## 🏗️ Project Architecture

The application uses a multi-agent architecture:

1. **Financial Agent:** Retrieves financial information and company fundamentals.
2. **Web Search Agent:** Searches the web for relevant financial news and information.
3. **Team Coordinator:** Coordinates the specialist agents and combines their findings into a structured research report.
4. **Streamlit Application:** Provides the user interface, financial dashboard, stock chart, and research report.

## 📁 Project Structure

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
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/financial-ai-research-assistant.git
cd financial-ai-research-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

## 📊 Application Workflow

1. Enter a company name or stock ticker.
2. Select a historical period.
3. Load financial metrics and the interactive stock-price chart.
4. Enter a custom financial research question.
5. Click **Analyze Company**.
6. Let the AI agents collaborate and generate a structured research report.



## 🎯 Learning Outcomes

Through this project, I explored:

- Building and coordinating multiple AI agents.
- Integrating LLMs with external tools.
- Retrieving financial information using Python.
- Building interactive data visualizations.
- Developing an AI-powered web application.
- Handling API errors and external data retrieval failures.

## ⚠️ Disclaimer

This application is developed for educational and informational purposes only. It does not provide personalized financial or investment advice. Financial data may be delayed, incomplete, or inaccurate. Always verify information independently before making financial decisions.

## 👩‍💻 Author

**Pavani Papisetty**

B.Tech – Computer Science and Engineering (Data Science)

[GitHub](https://github.com/Pavani-papisetty) | [LinkedIn](https://linkedin.com/in/pavani-papisetty-ba90092bb)

