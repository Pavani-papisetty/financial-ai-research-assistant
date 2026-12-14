
import streamlit as st
import yfinance as yf
import plotly.express as px
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import existing multi-agent team
from agents.team_agent import financial_research_team

# Page configuration
st.set_page_config(
    page_title="Financial AI Research Assistant",
    page_icon="📊",
    layout="wide"
)

# Helper function to format large numbers cleanly
def format_market_cap(market_cap, currency_symbol="$"):
    if not market_cap:
        return "N/A"
    if market_cap >= 1e12:
        return f"{currency_symbol}{market_cap / 1e12:.2f}T"
    elif market_cap >= 1e9:
        return f"{currency_symbol}{market_cap / 1e9:.2f}B"
    elif market_cap >= 1e6:
        return f"{currency_symbol}{market_cap / 1e6:.2f}M"
    return f"{currency_symbol}{market_cap:,.0f}"

# Application heading
st.title("📊 Financial AI Multi-Agent Research Assistant")

st.write(
    "Research companies using AI-powered financial analysis "
    "and web-based financial news research."
)

st.warning(
    "Disclaimer: This application is for educational and "
    "informational purposes only. It does not provide "
    "personalized financial advice."
)

st.divider()

# ---------------------------------------------------------
# SECTION 1: Stock Metrics & Interactive Chart (Independent of AI)
# ---------------------------------------------------------
st.subheader("📈 Stock Overview & Historical Price Chart")

chart_col1, chart_col2 = st.columns([2, 1])

with chart_col1:
    chart_ticker = st.text_input(
        "Enter stock ticker (use .NS for NSE, e.g., TCS.NS, INFY.NS, NVDA)",
        value="TCS.NS",
        key="chart_ticker"
    )

with chart_col2:
    period = st.selectbox(
        "Select historical period",
        options=["1mo", "3mo", "6mo", "1y", "2y", "5y"],
        index=3
    )

if st.button("📊 Load Stock Metrics & Chart"):
    symbol = chart_ticker.strip().upper()
    if not symbol:
        st.error("Please enter a valid stock ticker symbol.")
    else:
        try:
            with st.spinner(f"Fetching metrics and historical prices for {symbol}..."):
                ticker_obj = yf.Ticker(symbol)
                hist = ticker_obj.history(period=period)

                if hist.empty:
                    st.warning(
                        f"No market data found for '{symbol}'. "
                        "Please check the ticker symbol (e.g., NVDA, AAPL, TCS.NS)."
                    )
                else:
                    info = ticker_obj.info or {}
                    currency = info.get("currency", "USD")
                    curr_symbol = "₹" if currency == "INR" else "$"

                    # Calculate latest price & period change
                    latest_close = hist["Close"].iloc[-1]
                    start_close = hist["Close"].iloc[0]
                    pct_change = ((latest_close - start_close) / start_close) * 100

                    market_cap = info.get("marketCap")
                    pe_ratio = info.get("trailingPE")
                    high_52w = info.get("fiftyTwoWeekHigh")
                    low_52w = info.get("fiftyTwoWeekLow")
                    company_name = info.get("shortName", symbol)

                    st.markdown(f"#### {company_name} (`{symbol}`)")

                    # 4-Column Key Financial Metrics Row
                    m1, m2, m3, m4 = st.columns(4)

                    with m1:
                        st.metric(
                            label=f"Current Price ({currency})",
                            value=f"{curr_symbol}{latest_close:,.2f}",
                            delta=f"{pct_change:+.2f}% ({period})"
                        )
                    with m2:
                        st.metric(
                            label="Market Cap",
                            value=format_market_cap(market_cap, curr_symbol)
                        )
                    with m3:
                        st.metric(
                            label="Trailing P/E Ratio",
                            value=f"{pe_ratio:.2f}" if isinstance(pe_ratio, (int, float)) else "N/A"
                        )
                    with m4:
                        if isinstance(high_52w, (int, float)) and isinstance(low_52w, (int, float)):
                            range_str = f"{curr_symbol}{low_52w:,.0f} - {curr_symbol}{high_52w:,.0f}"
                        else:
                            range_str = "N/A"
                        st.metric(
                            label="52-Week Range",
                            value=range_str
                        )

                    # Interactive Plotly Line Chart
                    fig = px.line(
                        hist,
                        x=hist.index,
                        y="Close",
                        title=f"{symbol} Closing Price ({period})",
                        labels={"x": "Date", "Close": f"Closing Price ({currency})"}
                    )
                    fig.update_layout(hovermode="x unified")
                    st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(f"Could not load stock metrics and chart: {e}")

st.divider()

# ---------------------------------------------------------
# SECTION 2: Multi-Agent AI Research Report
# ---------------------------------------------------------
st.subheader("🔍 AI Multi-Agent Company Research")

company = st.text_input(
    "Enter company name or stock ticker",
    value="TCS.NS",
    placeholder="Example: NVIDIA, NVDA, or TCS.NS"
)

question = st.text_area(
    "What would you like to research?",
    value="Analyze the company's financial performance, "
          "business fundamentals, recent news, and key risks."
)

if st.button("🚀 Analyze Company", type="primary"):
    if not company.strip():
        st.error("Please enter a company name or stock ticker.")
    elif not question.strip():
        st.error("Please enter a research question.")
    else:
        prompt = f"""
        Conduct financial research on: {company}

        Research question:
        {question}

        Use the available financial data and news research tools.
        Provide a structured report with:
        1. Company overview
        2. Financial performance
        3. Business fundamentals
        4. Recent news and developments
        5. Opportunities and risks
        6. Overall research summary
        """
        with st.spinner(f"AI Agents are researching {company.strip()}..."):
            try:
                response = financial_research_team.run(prompt)
                content = response.content if response and response.content else ""

                if "rate_limit_exceeded" in content or "429" in content:
                    st.warning(
                        "⚠️ Groq API rate limit reached. Please wait a minute and try again. "
                        "(You can still use the Stock Metrics & Chart dashboard above!)"
                    )
                elif not content.strip():
                    st.warning("No report was generated. Please try rephrasing your research question.")
                else:
                    st.success("Research completed!")
                    st.subheader(f"📋 Research Report: {company.strip()}")
                    st.markdown(content)
            except Exception as e:
                error_msg = str(e)
                if "rate_limit_exceeded" in error_msg or "429" in error_msg:
                    st.warning(
                        "⚠️ Groq API rate limit reached. Please wait a minute and try again. "
                        "(You can still use the Stock Metrics & Chart dashboard above!)"
                    )
                else:
                    st.error(f"Error generating research report: {e}")
