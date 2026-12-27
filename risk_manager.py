def calculate_position_size(
    account_balance,
    risk_percent,
    entry_price,
    stop_loss
):
    if account_balance <= 0:
        raise ValueError("Balance must be positive")

    if not 0 < risk_percent <= 100:
        raise ValueError("Risk percent must be between 0 and 100")

    if entry_price <= 0 or stop_loss <= 0:
        raise ValueError("Prices must be positive")

    price_distance = abs(entry_price - stop_loss)

    if price_distance == 0:
        raise ValueError("Entry and stop-loss cannot be equal")

    risk_amount = account_balance * risk_percent / 100

    position_size = risk_amount / price_distance

    return {
        "Risk Amount": round(risk_amount, 2),
        "Price Distance": round(price_distance, 6),
        "Position Size": round(position_size, 6)
    }


def calculate_risk_reward(
    entry_price,
    stop_loss,
    take_profit
):
    if entry_price <= 0 or stop_loss <= 0 or take_profit <= 0:
        raise ValueError("Prices must be positive")

    risk = abs(entry_price - stop_loss)
    reward = abs(take_profit - entry_price)

    if risk == 0:
        raise ValueError("Risk cannot be zero")

    ratio = reward / risk

    return {
        "Risk": round(risk, 6),
        "Reward": round(reward, 6),
        "Risk Reward Ratio": f"1:{ratio:.2f}"
    }


def calculate_drawdown(equity_values):
    if not equity_values:
        return 0

    peak = equity_values[0]
    max_drawdown = 0

    for value in equity_values:
        peak = max(peak, value)

        if peak > 0:
            drawdown = (peak - value) / peak * 100
            max_drawdown = max(max_drawdown, drawdown)

    return round(max_drawdown, 2)
