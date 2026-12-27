
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="AI Trading Research Lab",
    page_icon="📊",
    layout="wide"
)

st.title("AI Trading Research Lab")
st.caption(
    "Educational Strategy Research & Backtesting Platform"
)

st.sidebar.title("Research Settings")

symbol = st.sidebar.selectbox(
    "Research Asset",
    ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT"]
)

timeframe = st.sidebar.selectbox(
    "Timeframe",
    ["5m", "15m", "1h", "4h"]
)

initial_capital = st.sidebar.number_input(
    "Virtual Capital",
    min_value=100,
    value=1000
)

risk = st.sidebar.slider(
    "Simulation Risk (%)",
    0.1, 2.0, 1.0
)

st.sidebar.info("Offline Research Mode")

# Generate sample market data
@st.cache_data
def generate_market_data(n):
    np.random.seed(42)

    returns = np.random.normal(0, 0.002, n)
    close = 100 * np.exp(np.cumsum(returns))

    df = pd.DataFrame({"Close": close})

    df["Open"] = df["Close"].shift(1)
    df.loc[0, "Open"] = df.loc[0, "Close"]

    df["High"] = df[["Open", "Close"]].max(axis=1) * 1.002
    df["Low"] = df[["Open", "Close"]].min(axis=1) * 0.998

    return df

df = generate_market_data(1000)

# Technical Indicators
df["EMA21"] = df["Close"].ewm(span=21).mean()
df["EMA50"] = df["Close"].ewm(span=50).mean()

delta = df["Close"].diff()
gain = delta.clip(lower=0).rolling(14).mean()
loss = -delta.clip(upper=0).rolling(14).mean()

rs = gain / loss.replace(0, np.nan)
df["RSI"] = 100 - (100 / (1 + rs))

ema12 = df["Close"].ewm(span=12).mean()
ema26 = df["Close"].ewm(span=26).mean()

df["MACD"] = ema12 - ema26
df["MACD_Signal"] = df["MACD"].ewm(span=9).mean()

# Strategy Research
df["Signal"] = "WAIT"

buy = (
    (df["EMA21"] > df["EMA50"]) &
    (df["RSI"] > 50) &
    (df["MACD"] > df["MACD_Signal"])
)

sell = (
    (df["EMA21"] < df["EMA50"]) &
    (df["RSI"] < 50) &
    (df["MACD"] < df["MACD_Signal"])
)

df.loc[buy, "Signal"] = "BUY"
df.loc[sell, "Signal"] = "SELL"

# Historical simulation
df["Position"] = np.select(
    [buy, sell],
    [1, -1],
    default=0
)

df["Next_Return"] = (
    df["Close"].pct_change().shift(-1).fillna(0)
)

df["Strategy_Return"] = (
    df["Position"].shift(1).fillna(0)
    * df["Next_Return"]
)

df["Equity"] = (
    initial_capital *
    (1 + df["Strategy_Return"]).cumprod()
)

df["Peak"] = df["Equity"].cummax()

df["Drawdown"] = (
    df["Equity"] / df["Peak"] - 1
) * 100

# Dashboard
st.header("Market Research Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Asset", symbol)
c2.metric("Timeframe", timeframe)
c3.metric("Virtual Equity", f"${df['Equity'].iloc[-1]:,.2f}")
c4.metric("Latest Signal", df["Signal"].iloc[-1])

st.divider()

# Candlestick chart
st.subheader("Technical Market Analysis")

fig = go.Figure()

fig.add_trace(go.Candlestick(
    x=df.index,
    open=df["Open"],
    high=df["High"],
    low=df["Low"],
    close=df["Close"],
    name="Candles"
))

fig.add_trace(go.Scatter(
    x=df.index,
    y=df["EMA21"],
    name="EMA 21"
))

fig.add_trace(go.Scatter(
    x=df.index,
    y=df["EMA50"],
    name="EMA 50"
))

fig.update_layout(
    height=500,
    xaxis_rangeslider_visible=False
)

st.plotly_chart(fig, use_container_width=True)

# Strategy performance
st.header("Strategy Performance")

returns = df["Strategy_Return"]

wins = (returns > 0).sum()
losses = (returns < 0).sum()
total = wins + losses

win_rate = wins / total * 100 if total else 0

gross_profit = returns[returns > 0].sum()
gross_loss = abs(returns[returns < 0].sum())

profit_factor = (
    gross_profit / gross_loss
    if gross_loss > 0 else 0
)

a, b, c = st.columns(3)

a.metric("Win Rate", f"{win_rate:.2f}%")
b.metric("Profit Factor", f"{profit_factor:.2f}")
c.metric(
    "Maximum Drawdown",
    f"{df['Drawdown'].min():.2f}%"
)

st.subheader("Virtual Equity Curve")
st.line_chart(df["Equity"])

st.subheader("Latest Research Signals")
st.dataframe(
    df[[
        "Close", "EMA21", "EMA50",
        "RSI", "MACD", "Signal"
    ]].tail(20),
    use_container_width=True
)

st.warning(
    "Educational offline prototype. "
    "Data is randomly generated, not real market data. "
    "No exchange connection or real orders."
)
