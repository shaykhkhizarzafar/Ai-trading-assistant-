
import pandas as pd
import numpy as np


def generate_strategy_signals(df):

    data = df.copy()

    required = [
        "Close",
        "EMA21",
        "EMA50",
        "RSI",
        "MACD",
        "MACD_Signal"
    ]

    for col in required:
        if col not in data.columns:
            raise ValueError(f"Missing column: {col}")

    buy_1 = (
        (data["EMA21"] > data["EMA50"]) &
        (data["RSI"] > 50)
    )

    sell_1 = (
        (data["EMA21"] < data["EMA50"]) &
        (data["RSI"] < 50)
    )

    buy_2 = (
        (data["MACD"] > data["MACD_Signal"]) &
        (data["EMA21"] > data["EMA50"])
    )

    sell_2 = (
        (data["MACD"] < data["MACD_Signal"]) &
        (data["EMA21"] < data["EMA50"])
    )

    data["EMA_RSI_SIGNAL"] = np.select(
        [buy_1, sell_1],
        [1, -1],
        default=0
    )

    data["MACD_TREND_SIGNAL"] = np.select(
        [buy_2, sell_2],
        [1, -1],
        default=0
    )

    data["COMBINED_SIGNAL"] = np.select(
        [buy_1 & buy_2, sell_1 & sell_2],
        [1, -1],
        default=0
    )

    return data


def compare_strategies(df):

    return {
        "EMA + RSI": "EMA_RSI_SIGNAL",
        "MACD + Trend": "MACD_TREND_SIGNAL",
        "Combined": "COMBINED_SIGNAL"
    }
