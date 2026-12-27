import pandas as pd


def detect_bos(df, lookback=10):
    data = df.copy()

    data["Previous_High"] = (
        data["High"].shift(1).rolling(lookback).max()
    )

    data["Previous_Low"] = (
        data["Low"].shift(1).rolling(lookback).min()
    )

    data["BOS_Bullish"] = (
        data["Close"] > data["Previous_High"]
    )

    data["BOS_Bearish"] = (
        data["Close"] < data["Previous_Low"]
    )

    return data


def detect_choch(df, lookback=10):
    data = df.copy()

    data["Previous_High"] = (
        data["High"].shift(1).rolling(lookback).max()
    )

    data["Previous_Low"] = (
        data["Low"].shift(1).rolling(lookback).min()
    )

    bullish_break = (
        data["Close"] > data["Previous_High"]
    )

    bearish_break = (
        data["Close"] < data["Previous_Low"]
    )

    previous_trend = []

    for i in range(len(data)):
        if i == 0:
            previous_trend.append(0)
        else:
            previous_trend.append(previous_trend[-1])

        if bullish_break.iloc[i]:
            previous_trend[-1] = 1

        elif bearish_break.iloc[i]:
            previous_trend[-1] = -1

    data["Previous_Trend"] = previous_trend

    data["CHoCH_Bullish"] = (
        (data["Previous_Trend"].shift(1) == -1)
        & bullish_break
    )

    data["CHoCH_Bearish"] = (
        (data["Previous_Trend"].shift(1) == 1)
        & bearish_break
    )

    return data


def detect_fvg(df):
    data = df.copy()

    data["Bullish_FVG"] = (
        data["Low"] > data["High"].shift(2)
    )

    data["Bearish_FVG"] = (
        data["High"] < data["Low"].shift(2)
    )

    data["FVG_Lower"] = None
    data["FVG_Upper"] = None

    bullish = data["Bullish_FVG"]
    bearish = data["Bearish_FVG"]

    data.loc[bullish, "FVG_Lower"] = (
        data["High"].shift(2)
    )

    data.loc[bullish, "FVG_Upper"] = (
        data["Low"]
    )

    data.loc[bearish, "FVG_Lower"] = (
        data["High"]
    )

    data.loc[bearish, "FVG_Upper"] = (
        data["Low"].shift(2)
    )

    return data


def analyze_smart_money(df):
    required = ["Open", "High", "Low", "Close"]

    for column in required:
        if column not in df.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    data = detect_bos(df)
    data = detect_choch(data)
    data = detect_fvg(data)

    return data
