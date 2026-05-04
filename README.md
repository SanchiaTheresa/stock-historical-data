# Stock Historical Data & Live Tracker

A complete, real-time stock tracker and analytical system in Python using the Yahoo Finance API (`yfinance`). The application outputs structured JSON data, making it extremely easy to use or integrate into other scripts.

## ✨ Features

- **Live Tracker (`live_tracker.py`)**: Focuses on quick, live price snapshots and daily trading ranges.
- **Historical & Technical Analyzer (`realtime.py`)**: Fetches 52-week price metrics, percentage returns, last 5 intraday 15m candles, and advanced technical trend analysis.
- **Auto-Refresh**: Both scripts refresh automatically every 30 seconds.
- **JSON Output**: All tracking data is returned in fully parsed, standard JSON format.

---

## 🛠️ Installation

Ensure you have Python 3.x installed, then install the required dependencies:

```bash
pip install yfinance pytz
```

---

## 🚀 How to Run

Pass any Yahoo Finance stock ticker as a command line argument (e.g., `HDFCBANK.NS`, `RELIANCE.NS`, `TMPV.NS`, `AAPL`).

### 1. Live Price & Today's Range
Use `live_tracker.py` for real-time live price tracking:

```bash
python3 live_tracker.py HDFCBANK.NS
```

#### Output Sample:
```json
{
  "timestamp": "04/05/2026, 03:52:20 PM",
  "symbol": "HDFCBANK.NS",
  "name": "HDFC BANK LTD",
  "marketState": "POSTPOST",
  "livePrice": {
    "price": 779.4,
    "change": 4.9,
    "changePct": 0.63,
    "open": 772.6,
    "prevClose": 774.5,
    "volume": 42805634
  },
  "todaysBounds": {
    "upperBound": 786.2,
    "lowerBound": 772.6,
    "average": 779.64
  }
}
```

### 2. Historical & Technical Analysis
Use `realtime.py` for detailed historical analysis and technical insights:

```bash
python3 realtime.py HDFCBANK.NS
```

#### Output Sample:
```json
{
  "timestamp": "04/05/2026, 03:54:19 PM",
  "symbol": "HDFCBANK.NS",
  "name": "HDFC BANK LTD",
  "marketState": "POSTPOST",
  "fiftyTwoWeekBounds": {
    "upperBound": 1020.5,
    "lowerBound": 726.65,
    "average": 943.67
  },
  "historicalReturns": {
    "oneMonth": 1.09,
    "threeMonths": -18.22,
    "sixMonths": -20.89,
    "oneYear": -18.43
  },
  "intradayPerformance": [
    {
      "time": "04/05/2026, 02:38:00 PM",
      "open": 776.7,
      "high": 777.8,
      "low": 776.25,
      "close": 777.25,
      "volume": 641257
    }
  ],
  "keyObservations": {
    "trend": "Downtrend",
    "volumeSpike": true,
    "sessionHigh": {
      "high": 786.2,
      "time": "04/05/2026, 09:53:00 AM"
    },
    "peakVolume": {
      "volume": 3514154,
      "time": "04/05/2026, 03:38:00 PM"
    }
  }
}
```

---

## 🛑 How to Stop

To stop the auto-refreshing tracker, press **`Ctrl + C`** in your terminal.
