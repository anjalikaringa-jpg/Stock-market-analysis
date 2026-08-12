"""
stock_analysis.py

A simple project that:
1. Reads real historical stock price data for TCS (Tata Consultancy
   Services, NSE: TCS) from a CSV file
2. Calculates moving averages to smooth out price noise and reveal trends
3. Uses a basic Linear Regression model to project the short-term trend
4. Plots everything on a chart and saves it as an image

This mirrors what many beginner "stock trend" tutorials teach, using
Pandas for data handling, NumPy for numerical work, and scikit-learn
for the machine learning model.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")  # lets matplotlib save charts without needing a display
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# -------------------------------------------------
# STEP 1: Load the data
# -------------------------------------------------
df = pd.read_csv("stock_data.csv", parse_dates=["Date"])
print("Loaded", len(df), "rows of real TCS (NSE) stock data")
print(df.head())

# -------------------------------------------------
# STEP 2: Calculate moving averages
# -------------------------------------------------
# A moving average smooths out daily price noise so the underlying
# trend is easier to see. A 10-day average reacts quickly to changes;
# a 30-day average shows the longer-term trend.
df["MA10"] = df["Close"].rolling(window=10).mean()
df["MA30"] = df["Close"].rolling(window=30).mean()

# -------------------------------------------------
# STEP 3: Simple trend prediction using Linear Regression
# -------------------------------------------------
# We convert dates into simple day-numbers (0, 1, 2, ...) so the
# model has a numeric input to learn from.
df["DayNumber"] = np.arange(len(df))

# We train the model only on the last 60 days, so it captures the
# recent trend rather than the entire multi-month history.
recent = df.tail(60)

X = recent[["DayNumber"]]     # input: day number
y = recent["Close"]           # output: closing price

model = LinearRegression()
model.fit(X, y)

# Predict the next 15 business days using the trend the model learned.
future_days = np.arange(df["DayNumber"].iloc[-1] + 1, df["DayNumber"].iloc[-1] + 16).reshape(-1, 1)
future_prices = model.predict(future_days)

# Print whether the model thinks the trend is going up or down.
trend_direction = "UPWARD" if model.coef_[0] > 0 else "DOWNWARD"
print(f"\nBased on the last 60 days, the short-term trend looks {trend_direction}.")
print(f"Trend slope: {model.coef_[0]:.4f} rupees/day")

# -------------------------------------------------
# STEP 4: Plot everything
# -------------------------------------------------
plt.figure(figsize=(12, 6))
plt.plot(df["Date"], df["Close"], label="Closing Price", color="steelblue", linewidth=1)
plt.plot(df["Date"], df["MA10"], label="10-Day Moving Average", color="orange")
plt.plot(df["Date"], df["MA30"], label="30-Day Moving Average", color="green")

# Plot the predicted future trend line
future_dates = pd.bdate_range(start=df["Date"].iloc[-1], periods=16)[1:]
plt.plot(future_dates, future_prices, label="Predicted Trend (Next 15 Days)",
         color="red", linestyle="--")

plt.title("Stock Price Trend Analysis")
plt.xlabel("Date")
plt.ylabel("Price (\u20b9)")
plt.legend()
plt.tight_layout()
plt.savefig("trend_chart.png", dpi=120)
print("\nChart saved as trend_chart.png")
