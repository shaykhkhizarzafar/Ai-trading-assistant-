
from strategy_engine import compare_strategies, generate_strategy_signals
from backtesting import run_backtest


def research_strategies(df):

    data = generate_strategy_signals(df)

    strategies = compare_strategies(data)

    reports = {}

    for strategy_name, signal_column in strategies.items():

        tested_data, metrics = run_backtest(
            data,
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
        key=lambda x: x["Return"],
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

    return [
        f"Best historical result: {report['Best Historical Strategy']}",
        f"Historical return: {report['Historical Return (%)']}%",
        f"Maximum drawdown: {report['Maximum Drawdown (%)']}%",
        "Past performance does not guarantee future results."
    ]
