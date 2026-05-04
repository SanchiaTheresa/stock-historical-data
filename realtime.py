"""
realtime.py — Python equivalent of realtime.js
Historical & Technical Analyzer (Outputs JSON).

Usage:
    python3 realtime.py HDFCBANK.NS
"""

import sys
import os
import time
import json

# Add project root to path so tools/ is importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tools.stock_data import (
    get_real_time_quote,
    get_intraday_data,
    get_historical_data,
    calculate_return,
    detect_trend,
    detect_volume_spike,
    get_price_range,
)

SYMBOL = sys.argv[1] if len(sys.argv) > 1 else "TMPV.NS"
INTERVAL_SECONDS = 30


def display(historical_data: dict):
    intraday = get_intraday_data(SYMBOL, "15m")
    quote = get_real_time_quote(SYMBOL)
    if not quote:
        print(json.dumps({"error": "Could not fetch quote"}, indent=2))
        return

    one_month = historical_data["1mo"]
    three_month = historical_data["3mo"]
    six_month = historical_data["6mo"]
    one_year = historical_data["1y"]

    current_price = quote["price"]

    # Historical returns
    r1m = calculate_return(current_price, one_month[0]["close"] if one_month else 0)
    r3m = calculate_return(current_price, three_month[0]["close"] if three_month else 0)
    r6m = calculate_return(current_price, six_month[0]["close"] if six_month else 0)
    r1y = calculate_return(current_price, one_year[0]["close"] if one_year else 0)

    # Price ranges
    range_today = get_price_range(intraday)
    range_1y = get_price_range(one_year)

    # Technical
    trend = detect_trend(intraday)
    vol_spike = detect_volume_spike(intraday)
    highest_candle = max(intraday, key=lambda c: c["high"]) if intraday else None
    high_vol_candle = max(intraday, key=lambda c: c["volume"]) if intraday else None
    last_5 = intraday[-5:] if intraday else []

    output = {
        "timestamp": quote["timestamp"],
        "symbol": quote["symbol"],
        "name": quote["name"],
        "marketState": quote["market_state"],
        "todaysBounds": {
            "upperBound": range_today["upper_bound"],
            "lowerBound": range_today["lower_bound"],
            "average": range_today["average_close"],
        },
        "fiftyTwoWeekBounds": {
            "upperBound": range_1y["upper_bound"],
            "lowerBound": range_1y["lower_bound"],
            "average": range_1y["average_close"],
        },
        "historicalReturns": {
            "oneMonth": round(r1m, 2),
            "threeMonths": round(r3m, 2),
            "sixMonths": round(r6m, 2),
            "oneYear": round(r1y, 2),
        },
        "intradayPerformance": [
            {
                "time": c["time"],
                "open": c["open"],
                "high": c["high"],
                "low": c["low"],
                "close": c["close"],
                "volume": c["volume"],
            } for c in last_5
        ],
        "keyObservations": {
            "trend": trend,
            "volumeSpike": vol_spike,
            "sessionHigh": {
                "high": highest_candle["high"] if highest_candle else None,
                "time": highest_candle["time"] if highest_candle else None,
            },
            "peakVolume": {
                "volume": high_vol_candle["volume"] if high_vol_candle else None,
                "time": high_vol_candle["time"] if high_vol_candle else None,
            }
        }
    }

    print(json.dumps(output, indent=2))


def main():
    # Fetch historical data once
    historical_data = {
        "1mo": get_historical_data(SYMBOL, "1mo"),
        "3mo": get_historical_data(SYMBOL, "3mo"),
        "6mo": get_historical_data(SYMBOL, "6mo"),
        "1y":  get_historical_data(SYMBOL, "1y"),
    }

    try:
        while True:
            display(historical_data)
            time.sleep(INTERVAL_SECONDS)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
