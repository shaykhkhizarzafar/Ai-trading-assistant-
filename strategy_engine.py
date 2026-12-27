
import pandas as pd
import numpy as np


def generate_strategy_signals(df):
    """
    Educational strategy research.
    """

    data = df.copy()

    required = [
        "Close",
        "EMA21",
        "EMA50",
        "RSI",
        "MACD",
        "MACD_Signal"
    ]

    missing = [
        col for col in required
        if col not in data.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns: {missing}"
        )

    data["EMA_RSI"] = "WAIT"
    data["MACD_TREND"] = "WAIT"
    data["COMBINED"] = "WAIT"

    # Strategy 1: EMA + RSI

    buy_1 = (
        (data["EMA21"] > data["EMA50"]) &
        (data["RSI"] > 50)
    )

    sell_1 = (
        (data["EMA21"] < data["EMA50"]) &
        (data["RSI"] < 50)
    )

    data.loc[buy_1, "EMA_RSI"] = "BUY"
    data.loc[sell_1, "EMA_RSI"] = "SELL"

    # Strategy 2: MACD + Trend

    buy_2 = (
        (data["MACD"] > data["MACD_Signal"]) &
        (data["EMA21"] > data["EMA50"])
    )

    sell_2 = (
        (data["MACD"] < data["MACD_Signal"]) &
        (data["EMA21"] < data["EMA50"])
    )

    data.loc[buy_2, "MACD_TREND"] = "BUY"
    data.loc[sell_2, "MACD_TREND"] = "SELL"

    # Strategy 3: Combined confirmation

    data.loc[
        buy_1 & buy_2,
        "COMBINED"
    ] = "BUY"

    data.loc[
        sell_1 & sell_2,
        "COMBINED"
    ] = "SELL"

    return data


def evaluate_strategy(df, signal_column):

    data = df.copy()

    data["Position"] = np.select(
        [
            data[signal_column] == "BUY",
            data[signal_column] == "SELL"
        ],
        [1, -1],
        default=0
    )

    data["Market_Return"] = (
        data["Close"].pct_change().shift(-1)
    )

    data["Strategy_Return"] = (
        data["Position"] *
        data["Market_Return"]
    )

    returns = data["Strategy_Return"].dropna()

    wins = int((returns > 0).sum())
    losses = int((returns < 0).sum())

    total = wins + losses

    win_rate = (
        wins / total * 100
        if total else 0
    )

    gross_profit = returns[
        returns > 0
    ].sum()

    gross_loss = abs(
        returns[returns < 0].sum()
    )

    profit_factor = (
        gross_profit / gross_loss
        if gross_loss else 0
    )

    equity = (1 + returns).cumprod()

    drawdown = (
        equity / equity.cummax() - 1
    )

    return {
        "strategy": signal_column,
        "total_signals": int(
            (data["Position"] != 0).sum()
        ),
        "wins": wins,
        "losses": losses,
        "win_rate": round(win_rate, 2),
        "profit_factor": round(profit_factor, 2),
        "total_return_percent": round(
            (equity.iloc[-1] - 1) * 100, 2
        ) if len(equity) else 0,
        "max_drawdown_percent": round(
            drawdown.min() * 100, 2
        ) if len(drawdown) else 0
    }


def compare_strategies(df):

    data = generate_strategy_signals(df)

    results = []

    for column in [
        "EMA_RSI",
        "MACD_TREND",
        "COMBINED"
    ]:

        results.append(
            evaluate_strategy(data, column)
        )

    return pd.DataFrame(results)
