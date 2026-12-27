
import pandas as pd
import numpy as np


def calculate_ema(data, period):
    return data.ewm(
        span=period,
        adjust=False
    ).mean()


def calculate_rsi(data, period=14):
    delta = data.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(
        alpha=1 / period,
        min_periods=period,
        adjust=False
    ).mean()

    avg_loss = loss.ewm(
        alpha=1 / period,
        min_periods=period,
        adjust=False
    ).mean()

    rs = avg_gain / avg_loss.replace(0, np.nan)

    rsi = 100 - (100 / (1 + rs))

    rsi = rsi.mask(
        (avg_loss == 0) & (avg_gain > 0),
        100
    )

    rsi = rsi.mask(
        (avg_gain == 0) & (avg_loss > 0),
        0
    )

    return rsi


def calculate_macd(data):
    ema12 = calculate_ema(data, 12)
    ema26 = calculate_ema(data, 26)

    macd = ema12 - ema26

    signal = calculate_ema(macd, 9)

    histogram = macd - signal

    return macd, signal, histogram


def calculate_bollinger_bands(data, period=20):
    middle = data.rolling(period).mean()

    std = data.rolling(period).std()

    upper = middle + (2 * std)
    lower = middle - (2 * std)

    return upper, middle, lower


def calculate_atr(df, period=14):
    high = df["High"]
    low = df["Low"]
    close = df["Close"]

    previous_close = close.shift(1)

    tr = pd.concat(
        [
            high - low,
            (high - previous_close).abs(),
            (low - previous_close).abs()
        ],
        axis=1
    ).max(axis=1)

    return tr.ewm(
        alpha=1 / period,
        min_periods=period,
        adjust=False
    ).mean()


def calculate_all_indicators(df):
    data = df.copy()

    required = ["Open", "High", "Low", "Close"]

    for column in required:
        if column not in data.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    data["EMA21"] = calculate_ema(
        data["Close"], 21
    )

    data["EMA50"] = calculate_ema(
        data["Close"], 50
    )

    data["EMA200"] = calculate_ema(
        data["Close"], 200
    )

    data["RSI"] = calculate_rsi(
        data["Close"], 14
    )

    macd, signal, histogram = calculate_macd(
        data["Close"]
    )

    data["MACD"] = macd
    data["MACD_Signal"] = signal
    data["MACD_Histogram"] = histogram

    upper, middle, lower = calculate_bollinger_bands(
        data["Close"]
    )

    data["BB_Upper"] = upper
    data["BB_Middle"] = middle
    data["BB_Lower"] = lower

    data["ATR"] = calculate_atr(data)

    return data
