import pandas as pd
import numpy as np

from strategy_engine import compare_strategies
from backtesting import run_backtest


def research_strategies(df):
    results = compare_strategies(df)

    reports = {}

    for strategy_name, signal_column in results.items():

        tested_data, metrics = run_backtest(
            df,
            signal_column=signal_column
        )

        reports[strategy_name] = metrics

    return reports


def rank_strategies(reports):
    ranking = []

    for name, metrics in reports.items():

        ranking.append({
            "Strategy": name,
            "Return": metrics["Total Return (%)"],
            "Drawdown": metrics["Maximum Drawdown (%)"],
            "Trades": metrics["Total Trades"]
        })

    ranking.sort(
        key=lambda x: (
            x["Return"],
            x["Drawdown"]
        ),
        reverse=True
    )

    return ranking


def generate_research_report(df):

    reports = research_strategies(df)

    ranking = rank_strategies(reports)

    if not ranking:
        return {
            "Message": "No strategy results available."
        }

    best = ranking[0]

    return {
        "Best Historical Strategy": best["Strategy"],
        "Historical Return (%)": best["Return"],
        "Maximum Drawdown (%)": best["Drawdown"],
        "Total Trades": best["Trades"],
        "All Strategy Results": ranking
    }


def explain_strategy_result(report):

    if "Best Historical Strategy" not in report:
        return report["Message"]

    name = report["Best Historical Strategy"]
    performance = report["Historical Return (%)"]
    drawdown = report["Maximum Drawdown (%)"]

    explanation = []

    explanation.append(
        f"Best historical result: {name}"
    )

    explanation.append(
        f"Historical return: {performance}%"
    )

    explanation.append(
        f"Maximum drawdown: {drawdown}%"
    )

    if performance > 0:
        explanation.append(
            "The strategy showed a positive historical return."
        )
    else:
        explanation.append(
            "The strategy showed a negative or zero historical return."
        )

    if abs(drawdown) > 20:
        explanation.append(
            "Historical drawdown was high. Further testing is needed."
        )

    explanation.append(
        "Past performance does not guarantee future results."
    )

    return explanation
