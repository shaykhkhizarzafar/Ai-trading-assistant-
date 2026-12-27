from indicators import calculate_all_indicators
from smart_money import analyze_smart_money


def analyze_market(df):

    data = calculate_all_indicators(df)
    data = analyze_smart_money(data)

    latest = data.iloc[-1]

    bullish_points = []
    bearish_points = []

    # EMA Analysis
    if latest["EMA21"] > latest["EMA50"]:
        bullish_points.append("EMA21 above EMA50")
    else:
        bearish_points.append("EMA21 below EMA50")

    # RSI Analysis
    if latest["RSI"] > 50:
        bullish_points.append("RSI above 50")
    else:
        bearish_points.append("RSI below 50")

    # MACD Analysis
    if latest["MACD"] > latest["MACD_Signal"]:
        bullish_points.append("MACD bullish")
    else:
        bearish_points.append("MACD bearish")

    # Smart Money Analysis
    if bool(latest["BOS_Bullish"]):
        bullish_points.append("Bullish BOS detected")

    if bool(latest["BOS_Bearish"]):
        bearish_points.append("Bearish BOS detected")

    if bool(latest["CHoCH_Bullish"]):
        bullish_points.append("Bullish CHoCH detected")

    if bool(latest["CHoCH_Bearish"]):
        bearish_points.append("Bearish CHoCH detected")

    # Final Analysis
    bull_score = len(bullish_points)
    bear_score = len(bearish_points)

    if bull_score > bear_score:
        market_condition = "Bullish Bias"

    elif bear_score > bull_score:
        market_condition = "Bearish Bias"

    else:
        market_condition = "Neutral / Mixed"

    return {
        "Market Condition": market_condition,
        "Bullish Score": bull_score,
        "Bearish Score": bear_score,
        "Bullish Factors": bullish_points,
        "Bearish Factors": bearish_points,
        "Latest Price": round(float(latest["Close"]), 4),
        "RSI": round(float(latest["RSI"]), 2),
        "Note": "Educational analysis only. Not a guaranteed trading signal."
    }
