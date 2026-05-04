"""
realtime.py — Python equivalent of realtime.js
Real-time stock tracker that auto-refreshes every 30 seconds.

Usage:
    python3 realtime.py HDFCBANK.NS
    python3 realtime.py TMPV.NS
    python3 realtime.py RELIANCE.NS
"""

import sys
import os
import time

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

# ANSI color codes
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
RESET = "\033[0m"
BOLD = "\033[1m"

LINE = "━" * 80
DIVIDER = "─" * 80


def clear_screen():
    os.system("clear")


def colorize(value: float, suffix: str = "") -> str:
    display = f"{value:+.2f}{suffix}"
    if value > 0:
        return f"{GREEN}▲ {display}{RESET}"
    if value < 0:
        return f"{RED}▼ {display}{RESET}"
    return f"  {display}"


def display(historical_data: dict):
    intraday = get_intraday_data(SYMBOL, "15m")
    quote = get_real_time_quote(SYMBOL)
    if not quote:
        print("Could not fetch quote. Retrying...")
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

    clear_screen()
    print(LINE)
    print(f"  {BOLD}📈  HISTORICAL & TECHNICAL ANALYZER  —  {quote['timestamp']}{RESET}")
    print(LINE)
    print(f"  Symbol       : {quote['symbol']}  ({quote['name']})")
    print(f"  Market State : {quote['market_state']}")
    print(DIVIDER)
    print(f"  {BOLD}📆 52-Week Bounds (1 Year){RESET}")
    print(f"  Upper Bound  : ₹{range_1y['upper_bound']}")
    print(f"  Lower Bound  : ₹{range_1y['lower_bound']}")
    print(f"  Average      : ₹{range_1y['average_close']}")
    print(DIVIDER)
    print(f"  {BOLD}📊 Historical Returns{RESET}")
    print(f"  1 Month      : {colorize(r1m, '%')}")
    print(f"  3 Months     : {colorize(r3m, '%')}")
    print(f"  6 Months     : {colorize(r6m, '%')}")
    print(f"  1 Year       : {colorize(r1y, '%')}")
    print(DIVIDER)
    print(f"  {BOLD}🕯️  Intraday Performance — Last 5 Candles (15m){RESET}")
    print(f"  {'Time':<28} {'Open':>10} {'High':>10} {'Low':>10} {'Close':>10}  Volume")
    print("  " + "─" * 76)
    for c in last_5:
        arrow = f"{GREEN}▲{RESET}" if c["close"] >= c["open"] else f"{RED}▼{RESET}"
        print(
            f"  {arrow} {c['time']:<26} "
            f"₹{c['open']:>8.2f}  ₹{c['high']:>8.2f}  ₹{c['low']:>8.2f}  ₹{c['close']:>8.2f}  {c['volume']:>12,}"
        )
    print(DIVIDER)
    print(f"  {BOLD}🔍 Key Observations{RESET}")
    print(f"  Trend        : {trend}")
    if vol_spike:
        print(f"  Volume Spike : {YELLOW}⚡ YES — Unusual volume detected{RESET}")
    else:
        print(f"  Volume Spike : No")
    if highest_candle:
        print(f"  Session High : ₹{highest_candle['high']} at {highest_candle['time']}")
    if high_vol_candle:
        print(f"  Peak Volume  : {high_vol_candle['volume']:,} shares at {high_vol_candle['time']}")
    print(LINE)
    print(f"  🔄 Refreshing every {INTERVAL_SECONDS}s  |  Press Ctrl+C to stop")
    print(LINE)


def main():
    print(f"\n  Loading data for {SYMBOL}...\n")

    # Fetch historical data once (doesn't change every 30s)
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
        print("\n\n  Tracker stopped. Goodbye! 👋\n")


if __name__ == "__main__":
    main()
