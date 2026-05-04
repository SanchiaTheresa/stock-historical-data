"""
stock_data.py — Python equivalent of tools/stockData.js
Uses yfinance to fetch real-time and historical stock data.
"""

import yfinance as yf
from datetime import datetime, timedelta
import pytz

IST = pytz.timezone("Asia/Kolkata")


def get_real_time_quote(symbol: str) -> dict | None:
    """Get live price snapshot for a symbol."""
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.fast_info

        # fast_info provides regularMarketPrice, etc.
        price = round(info.last_price, 2)
        prev_close = round(info.previous_close, 2)
        change = round(price - prev_close, 2)
        change_pct = round((change / prev_close) * 100, 2)

        return {
            "symbol": symbol,
            "name": ticker.info.get("shortName") or ticker.info.get("longName") or symbol,
            "price": price,
            "change": change,
            "change_pct": change_pct,
            "day_high": round(info.day_high, 2),
            "day_low": round(info.day_low, 2),
            "volume": info.three_month_average_volume,  # fallback
            "open": round(info.open, 2),
            "prev_close": prev_close,
            "market_state": ticker.info.get("marketState", "UNKNOWN"),
            "timestamp": datetime.now(IST).strftime("%d/%m/%Y, %I:%M:%S %p"),
        }
    except Exception as e:
        print(f"Error fetching real-time quote: {e}")
        return None


def get_intraday_data(symbol: str, interval: str = "15m") -> list[dict]:
    """Fetch intraday candles for the last 1 trading day."""
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period="1d", interval=interval)

        if df.empty:
            raise ValueError("No intraday data received")

        candles = []
        for ts, row in df.iterrows():
            if any(v is None for v in [row["Open"], row["Close"], row["High"], row["Low"]]):
                continue
            if row["Volume"] == 0:
                continue
            candles.append({
                "time": ts.astimezone(IST).strftime("%d/%m/%Y, %I:%M:%S %p"),
                "open": round(row["Open"], 2),
                "high": round(row["High"], 2),
                "low": round(row["Low"], 2),
                "close": round(row["Close"], 2),
                "volume": int(row["Volume"]),
            })
        return candles
    except Exception as e:
        print(f"Error fetching intraday data: {e}")
        return []


def get_historical_data(symbol: str, period: str = "1mo") -> list[dict]:
    """Fetch daily historical candles for a given period (1mo, 3mo, 6mo, 1y)."""
    try:
        ticker = yf.Ticker(symbol)
        df = ticker.history(period=period, interval="1d")

        if df.empty:
            raise ValueError("No historical data received")

        candles = []
        for ts, row in df.iterrows():
            candles.append({
                "date": ts.strftime("%d/%m/%Y"),
                "open": round(row["Open"], 2) if row["Open"] else None,
                "high": round(row["High"], 2) if row["High"] else None,
                "low": round(row["Low"], 2) if row["Low"] else None,
                "close": round(row["Close"], 2) if row["Close"] else None,
                "volume": int(row["Volume"]) if row["Volume"] else 0,
            })
        return candles
    except Exception as e:
        print(f"Error fetching historical data: {e}")
        return []


def calculate_return(current: float, past: float) -> float:
    """Calculate percentage return."""
    if not past or past == 0:
        return 0.0
    return ((current - past) / past) * 100


def detect_trend(data: list[dict]) -> str:
    """Detect price trend from candle data."""
    if not data or len(data) < 3:
        return "Insufficient data"

    higher_highs = 0
    lower_lows = 0

    for i in range(1, len(data)):
        if data[i]["high"] > data[i - 1]["high"]:
            higher_highs += 1
        if data[i]["low"] < data[i - 1]["low"]:
            lower_lows += 1

    if higher_highs > lower_lows:
        return "Uptrend"
    if lower_lows > higher_highs:
        return "Downtrend"
    return "Sideways"


def detect_volume_spike(data: list[dict]) -> bool:
    """Detect if the latest candle has unusually high volume (>1.5x avg)."""
    if not data:
        return False
    volumes = [d["volume"] for d in data if d["volume"]]
    if not volumes:
        return False
    avg_volume = sum(volumes) / len(volumes)
    latest = data[-1]["volume"]
    return latest > 1.5 * avg_volume


def get_price_range(data: list[dict]) -> dict:
    """Get upper bound (max high), lower bound (min low), and average close."""
    if not data:
        return {"upper_bound": None, "lower_bound": None, "average_close": None}

    highs = [d["high"] for d in data if d.get("high")]
    lows = [d["low"] for d in data if d.get("low")]
    closes = [d["close"] for d in data if d.get("close")]

    return {
        "upper_bound": round(max(highs), 2) if highs else None,
        "lower_bound": round(min(lows), 2) if lows else None,
        "average_close": round(sum(closes) / len(closes), 2) if closes else None,
    }
