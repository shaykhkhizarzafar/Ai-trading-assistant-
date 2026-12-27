from risk_manager import calculate_risk_reward


def analyze_manual_trade(
    entry,
    stop_loss,
    take_profit,
    direction
):
    direction = direction.upper()

    if direction not in ["LONG", "SHORT"]:
        raise ValueError("Direction must be LONG or SHORT")

    if min(entry, stop_loss, take_profit) <= 0:
        raise ValueError("All prices must be positive")

    if direction == "LONG":
        if stop_loss >= entry or take_profit <= entry:
            raise ValueError("Invalid LONG trade levels")

    if direction == "SHORT":
        if stop_loss <= entry or take_profit >= entry:
            raise ValueError("Invalid SHORT trade levels")

    risk_reward = calculate_risk_reward(
        entry,
        stop_loss,
        take_profit
    )

    risk = abs(entry - stop_loss)
    reward = abs(take_profit - entry)

    risk_percent = (risk / entry) * 100
    reward_percent = (reward / entry) * 100

    ratio = reward / risk

    strengths = []
    weaknesses = []

    if ratio >= 2:
        strengths.append("Risk-to-reward ratio is at least 1:2")
    else:
        weaknesses.append("Risk-to-reward ratio is below 1:2")

    if risk_percent > 2:
        weaknesses.append("Price risk is relatively large")

    if not weaknesses:
        strengths.append("No basic price-level issue detected")

    return {
        "Direction": direction,
        "Entry": entry,
        "Stop Loss": stop_loss,
        "Take Profit": take_profit,
        "Potential Risk (%)": round(risk_percent, 2),
        "Potential Reward (%)": round(reward_percent, 2),
        "Risk Reward": risk_reward["Risk Reward Ratio"],
        "Strengths": strengths,
        "Weaknesses": weaknesses,
        "Note": "This is a mathematical review, not a market prediction."
    }
