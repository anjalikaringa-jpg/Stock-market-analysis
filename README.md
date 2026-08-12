# Stock Market Trend Analysis using Python

A data analysis project that studies real historical stock price data for
**Tata Consultancy Services (NSE: TCS)**, calculates moving averages to
identify trends, and uses a basic Linear Regression model to project a
short-term price trend.

## What this project does

1. **Loads real historical stock price data** for TCS (NSE: TCS) from a
   CSV file using Pandas
2. **Calculates moving averages** (10-day and 30-day) to smooth out daily
   price noise and reveal the underlying trend
3. **Trains a simple Linear Regression model** (scikit-learn) on the most
   recent 60 days of data to project the trend for the next 15 business days
4. **Visualizes everything** in a single chart using Matplotlib, showing:
   - Daily closing price
   - 10-day and 30-day moving averages
   - Predicted short-term trend line

## Data Source

Real daily price data (Open, High, Low, Close, Volume) for TCS, sourced
via Google Sheets' `GOOGLEFINANCE` function pulling from NSE, covering
January 2025 to August 2026.

## Tech Stack

- **Python 3**
- **Pandas** – data loading and manipulation
- **NumPy** – numerical calculations
- **scikit-learn** – Linear Regression model
- **Matplotlib** – data visualization

## How to run it

```bash
pip install pandas numpy matplotlib scikit-learn

python stock_analysis.py
```

This will produce:
- `trend_chart.png` – the final trend chart

## Sample Output

![Trend Chart](trend_chart.png)

```
Loaded 136 rows of real TCS (NSE) stock data
Based on the last 60 days, the short-term trend looks DOWNWARD.
Trend slope: -22.6636 rupees/day
```

## What I learned

- How to work with real-world time-series data using Pandas (rolling
  windows, date handling)
- How moving averages are used to identify trends in noisy price data
- The basics of training and using a Linear Regression model with
  scikit-learn
- How to visualize multiple data series on the same chart with Matplotlib
- How to source real financial data using Google Sheets' GOOGLEFINANCE
  function

## Notes

This is a learning project and the trend projection is a simple linear
model — it is not intended as real investment/trading advice. It
demonstrates core data analysis and basic machine learning concepts using
real market data.
