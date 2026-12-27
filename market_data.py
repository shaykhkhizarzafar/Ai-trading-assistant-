import pandas as pd
import numpy as np


def generate_sample_data(rows=500):
    np.random.seed(42)

    dates = pd.date_range(
        end=pd.Timestamp.now(),
        periods=rows,
        freq="5min"
    )

    changes = np.random.normal(
        loc=0.0001,
        scale=0.002,
        size=rows
    )

    close = 90000 * np.exp(
        np.cumsum(changes)
    )

    open_price = np.roll(close, 1)
    open_price[0] = close[0]

    high = np.maximum(
        open_price, close
    ) * (1 + np.random.uniform(0, 0.001, rows))

    low = np.minimum(
        open_price, close
    ) * (1 - np.random.uniform(0, 0.001, rows))

    volume = np.random.uniform(
        10, 1000, rows
    )

    df = pd.DataFrame({
        "Date": dates,
        "Open": open_price,
        "High": high,
        "Low": low,
        "Close": close,
        "Volume": volume
    })

    return df


def load_csv_data(file):
    df = pd.read_csv(file)

    required = [
        "Open",
        "High",
        "Low",
        "Close"
    ]

    for column in required:
        if column not in df.columns:
            raise ValueError(
                f"CSV is missing column: {column}"
            )

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    if "Volume" in df.columns:
        df["Volume"] = pd.to_numeric(
            df["Volume"],
            errors="coerce"
        )

    df = df.dropna(
        subset=required
    ).reset_index(drop=True)

    if df.empty:
        raise ValueError("CSV contains no valid market data.")

    if (df[["Open", "High", "Low", "Close"]] <= 0).any().any():
        raise ValueError("OHLC prices must be positive.")

    if (
        (df["High"] < df["Low"])
        | (df["High"] < df["Open"])
        | (df["High"] < df["Close"])
        | (df["Low"] > df["Open"])
        | (df["Low"] > df["Close"])
    ).any():
        raise ValueError("Invalid OHLC candle values.")

    return df


def get_data_summary(df):
    return {
        "Total Candles": len(df),
        "First Close": round(df["Close"].iloc[0], 2),
        "Latest Close": round(df["Close"].iloc[-1], 2),
        "Highest Price": round(df["High"].max(), 2),
        "Lowest Price": round(df["Low"].min(), 2)
    }
