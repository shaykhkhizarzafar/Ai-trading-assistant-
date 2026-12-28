 
import pandas as pd
import numpy as np


def run_backtest(
    df,
    signal_column="Signal",
    initial_balance=1000,
    fee_rate=0.001
):

    data = df.copy()

    if data.empty:
        raise ValueError("Market data is empty.")

    if signal_column not in data.columns:
        raise ValueError(
            f"Missing column: {signal_column}"
        )

    if initial_balance <= 0:
        raise ValueError("Initial balance must be positive.")

    if fee_rate < 0:
        raise ValueError("Fee rate cannot be negative.")

    data["Signal"] = pd.to_numeric(
        data[signal_column],
        errors="coerce"
    ).fillna(0).clip(-1, 1)

    # Execute signal on next candle
    data["Position"] = (
        data["Signal"].shift(1).fillna(0)
    )

    data["Market_Return"] = (
        data["Close"].pct_change().fillna(0)
    )

    data["Position_Change"] = (
        data["Position"].diff().abs()
    )

    data["Position_Change"] = (
        data["Position_Change"].fillna(
            abs(data["Position"].iloc[0])
        )
    )

    data["Trading_Fee"] = (
        data["Position_Change"] * fee_rate
    )

    data["Strategy_Return"] = (
        data["Position"] * data["Market_Return"]
        - data["Trading_Fee"]
    )

    data["Equity"] = (
        initial_balance *
        (1 + data["Strategy_Return"]).cumprod()
    )

    data["Buy_Hold_Equity"] = (
        initial_balance *
        (1 + data["Market_Return"]).cumprod()
    )

    peak = data["Equity"].cummax()

    drawdown = (
        data["Equity"] / peak - 1
    ) * 100

    total_return = (
        data["Equity"].iloc[-1] /
        initial_balance - 1
    ) * 100

    buy_hold_return = (
        data["Buy_Hold_Equity"].iloc[-1] /
        initial_balance - 1
    ) * 100

    results = {
        "Initial Balance": round(initial_balance, 2),
        "Final Balance": round(
            data["Equity"].iloc[-1], 2
        ),
        "Total Return (%)": round(total_return, 2),
        "Buy & Hold Return (%)": round(
            buy_hold_return, 2
        ),
        "Maximum Drawdown (%)": round(
            drawdown.min(), 2
        ),
        "Total Trades": int(
            (data["Position_Change"] > 0).sum()
        )
    }

    return data, results
