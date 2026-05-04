---
name: stock-historical-data
description: Use this skill to analyze intraday and historical stock data for any Yahoo Finance symbol, including returns, trend, momentum, volatility, support/resistance, 52-week position, and analytical trading signal.
---

# Skill: Stock Historical Data Analysis

## Purpose

Analyze intraday and historical stock data for a given stock symbol to support analytical buy / hold / avoid decisions.

This skill focuses on price action, historical returns, trend, volume, volatility, support/resistance, and data reliability.

## When to Use

Use this skill when the system needs to:

- Fetch stock price history
- Analyze 1D, 1W, 3W, 1M, 3M, 6M, 1Y, and 52-week performance
- Check intraday movement
- Detect trend, momentum, volatility, volume spike, breakout, breakdown, or consolidation
- Compare short-term and long-term stock behavior
- Support recommendation decisions using technical and historical data

## Inputs

- Stock Symbol: e.g., RELIANCE.NS, HDFCBANK.NS, TMPV.NS
- Time Window:
  - Intraday: 1D
  - Historical: 1W, 3W, 1M, 3M, 6M, 1Y, 52W
- Interval:
  - Intraday: 5m or 15m
  - Historical: 1d

## Tools Required

- `getIntradayData(symbol, interval)`
- `getHistoricalData(symbol, period, interval)`
- Primary data source: Yahoo Finance

## Workflow

1. Extract the stock symbol from the user request.
2. Validate the symbol.
   - NSE stocks must use `.NS`.
   - Example: RELIANCE.NS, HDFCBANK.NS, TMPV.NS.
3. Detect requested time window.
   - If no time window is provided, default to:
     - Intraday 1D
     - Historical 1M, 3M, 6M, 1Y
4. Fetch intraday data for today/live movement/recent candles.
5. Fetch historical daily data for longer windows.
6. Remove incomplete or invalid candles.
   - Ignore latest candle if volume is 0.
   - Ignore rows with missing open/high/low/close values.
7. Read open, high, low, close, adjusted close if available, and volume.
8. Calculate historical returns.
9. Detect trend, momentum, volume condition, support, resistance, and 52-week position.
10. Generate signal and confidence.
11. Return structured output only.

## Historical Return Calculation

Calculate returns for all available periods:

- 1 Week Return
- 3 Week Return
- 1 Month Return
- 3 Month Return
- 6 Month Return
- 1 Year Return
- 52 Week Return

Formula:

```text
Return % = ((Current Price - Past Price) / Past Price) * 100
