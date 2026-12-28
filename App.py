
import streamlit as st
import pandas as pd

from mentor_dashboard import show_mentor_dashboard
from market_data import generate_sample_data, load_csv_data
from signal_engine import analyze_market
from trade_analyzer import analyze_manual_trade
from ai_research import generate_research_report
from strategy_engine import generate_strategy_signals
from backtesting import run_backtest
from indicators import calculate_all_indicators


st.set_page_config(
    page_title="AI Trading Assistant",
    page_icon="📊",
    layout="wide"
)

st.title("AI Trading Assistant")
st.caption("Offline Market Research & Paper Trading Simulator")

st.warning(
    "Educational simulator only. "
    "No live exchange connection or real orders."
)

st.sidebar.header("Market Data")

data_source = st.sidebar.radio(
    "Choose Data Source",
    ["Sample Data", "Upload Historical CSV"]
)

if data_source == "Upload Historical CSV":
    uploaded_file = st.sidebar.file_uploader(
        "Upload CSV",
        type=["csv"]
    )

    if uploaded_file is not None:
        try:
            df = load_csv_data(uploaded_file)
        except Exception as error:
            st.error(str(error))
            st.stop()
    else:
        st.info("Upload a historical CSV file.")
        st.stop()
else:
    df = generate_sample_data()


tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Market Analysis",
    "Manual Trade Analyzer",
    "Strategy Research",
    "Paper Trading",
    "AI Trading Mentor"
])


with tab1:
    st.subheader("Market Analysis")

    analysis = analyze_market(df)

    st.metric(
        "Latest Price",
        analysis["Latest Price"]
    )

    st.metric(
        "Market Condition",
        analysis["Market Condition"]
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Bullish Factors")
        for item in analysis["Bullish Factors"]:
            st.write("🟢", item)

    with col2:
        st.subheader("Bearish Factors")
        for item in analysis["Bearish Factors"]:
            st.write("🔴", item)

    st.metric("RSI", analysis["RSI"])

    chart_data = calculate_all_indicators(df)

    st.line_chart(
        chart_data.set_index("Date")[[
            "Close", "EMA21", "EMA50"
        ]] if "Date" in chart_data.columns
        else chart_data[[
            "Close", "EMA21", "EMA50"
        ]]
    )


with tab2:
    st.subheader("Manual Trade Analyzer")

    direction = st.selectbox(
        "Trade Direction",
        ["LONG", "SHORT"]
    )

    entry = st.number_input(
        "Entry Price",
        min_value=0.01,
        value=100.0
    )

    stop_loss = st.number_input(
        "Stop Loss",
        min_value=0.01,
        value=98.0
    )

    take_profit = st.number_input(
        "Take Profit",
        min_value=0.01,
        value=104.0
    )

    if st.button("Analyze Trade"):
        try:
            result = analyze_manual_trade(
                entry,
                stop_loss,
                take_profit,
                direction
            )

            st.json(result)

        except ValueError as error:
            st.error(str(error))


with tab3:
    st.subheader("Strategy Research")

    if st.button("Compare Strategies"):
        try:
            research = generate_research_report(df)
            st.json(research)
        except Exception as error:
            st.error(str(error))


with tab4:
    st.subheader("Paper Trading")

    st.info(
        "Virtual trading module is available in paper_trading.py. "
        "Interactive account controls will be added after testing."
    )


with tab5:
    show_mentor_dashboard()


st.divider()

st.caption(
    "All results are educational and based on sample "
    "or user-provided historical data."
)
