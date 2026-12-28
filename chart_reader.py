
import pandas as pd


def inspect_chart_data(df):

    required_columns = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        return {
            "status": "error",
            "message": f"Missing columns: {missing}"
        }

    if df.empty:
        return {
            "status": "error",
            "message": "No chart data available."
        }

    latest = df.iloc[-1]

    report = {
        "status": "success",
        "latest_close": float(latest["Close"]),
        "latest_open": float(latest["Open"]),
        "latest_high": float(latest["High"]),
        "latest_low": float(latest["Low"]),
        "latest_volume": float(latest["Volume"]),
        "candles_analyzed": len(df)
    }

    return report
