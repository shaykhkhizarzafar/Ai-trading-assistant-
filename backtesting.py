import pandas as pd
import numpy as np


def run_backtest(
    df,
    signal_column="Signal",
    initial_balance=1000,
    fee_rate=0.001
):
    data = df.copy()

    required = ["Close", signal_column]

    for column in required:
        if column not in data.columns:
            raise ValueError(
                f"Missing column: {column}"
            )

    data["Signal"] = (
        data[signal_column]
        .fillna(0)
        .clip(-1, 1)
    )

    # Signal is used on the next candle
    data["Position"] = data["Signal"].shift(1).fillna(0)

    data["Market_Return"] = (
        data["Close"].pct_change().fillna(0)
    )

    data["Position_Change"] = (
        data["Position"].diff().abs()
    ).fillna(0)

    data["Trading_Fee"] = (
        data["Position_Change"] * fee_rate
    )

    data["Strategy_Return"] = (
        data["Position"] * data["Market_Return"]
        - data["Trading_Fee"]
    )

    data["Equity"] = (
        initial_balance
        * (1 + data["Strategy_Return"]).cumprod()
    )

    data["Buy_Hold_Equity"] = (
        initial_balance
        * (1 + data["Market_Return"]).cumprod()
    )

    total_return = (
        data["Equity"].iloc[-1] / initial_balance - 1
    ) * 100

    buy_hold_return = (
        data["Buy_Hold_Equity"].iloc[-1]
        / initial_balance - 1
    ) * 100

    peak = data["Equity"].cummax()

    drawdown = (
        data["Equity"] / peak - 1
    ) * 100

    max_drawdown = drawdown.min()

    results = {
        "Initial Balance": initial_balance,
        "Final Balance": round(data["Equity"].iloc[-1], 2),
        "Total Return (%)": round(total_return, 2),
        "Buy & Hold Return (%)": round(buy_hold_return, 2),
        "Maximum Drawdown (%)": round(max_drawdown, 2),
        "Total Trades": int(
            (data["Position_Change"] > 0).sum()
        )
    }

    return data, results
