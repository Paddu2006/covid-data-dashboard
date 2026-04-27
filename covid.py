# COVID Data Dashboard
# By Padma Shree
# Project 22 of 25

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Step 1 - Generate realistic COVID data for India
print("=== COVID DATA DASHBOARD — INDIA ===")
np.random.seed(42)

# Generate daily data from Jan 2020 to Dec 2022
dates = pd.date_range(start="2020-01-30", end="2022-12-31", freq="D")

# Simulate realistic wave patterns
n = len(dates)
wave1 = np.exp(-((np.arange(n) - 150) ** 2) / (2 * 50**2)) * 90000
wave2 = np.exp(-((np.arange(n) - 450) ** 2) / (2 * 40**2)) * 400000
wave3 = np.exp(-((np.arange(n) - 650) ** 2) / (2 * 30**2)) * 200000

daily_cases = (wave1 + wave2 + wave3 + np.random.normal(0, 5000, n)).clip(0)
daily_deaths = (daily_cases * 0.013 + np.random.normal(0, 100, n)).clip(0)
daily_recovered = (daily_cases * 0.95 + np.random.normal(0, 2000, n)).clip(0)

df = pd.DataFrame({
    "Date": dates,
    "Daily_Cases": daily_cases.astype(int),
    "Daily_Deaths": daily_deaths.astype(int),
    "Daily_Recovered": daily_recovered.astype(int)
})

df["Total_Cases"] = df["Daily_Cases"].cumsum()
df["Total_Deaths"] = df["Daily_Deaths"].cumsum()
df["Total_Recovered"] = df["Daily_Recovered"].cumsum()
df["Active_Cases"] = df["Total_Cases"] - df["Total_Deaths"] - df["Total_Recovered"]

print("Date range:", df["Date"].min().date(), "to", df["Date"].max().date())
print("Total records:", len(df))
print(f"\nTotal Cases    : {df['Total_Cases'].max():,}")
print(f"Total Deaths   : {df['Total_Deaths'].max():,}")
print(f"Total Recovered: {df['Total_Recovered'].max():,}")
print(f"Peak daily cases: {df['Daily_Cases'].max():,}")
print(f"Peak date: {df.loc[df['Daily_Cases'].idxmax(), 'Date'].date()}")

# Step 2 - Monthly summary
df["Month"] = df["Date"].dt.to_period("M")
monthly = df.groupby("Month")[["Daily_Cases", "Daily_Deaths"]].sum()
print("\n=== MONTHLY SUMMARY ===")
print(monthly.head(12))

# Step 3 - Charts
# Chart 1 - Daily cases trend
plt.figure(figsize=(14,6))
plt.plot(df["Date"], df["Daily_Cases"], color="blue", alpha=0.7)
plt.fill_between(df["Date"], df["Daily_Cases"], alpha=0.3, color="blue")
plt.title("Daily COVID-19 Cases in India (2020-2022)")
plt.xlabel("Date")
plt.ylabel("Daily Cases")
plt.tight_layout()
plt.savefig(r"C:\Users\Padma shree jena\Desktop\PadduDS_Journey\04_capstone\covid_dashboard\daily_cases.png")
plt.show()
print("Chart 1 saved!!")

# Chart 2 - Daily deaths
plt.figure(figsize=(14,6))
plt.plot(df["Date"], df["Daily_Deaths"], color="red", alpha=0.7)
plt.fill_between(df["Date"], df["Daily_Deaths"], alpha=0.3, color="red")
plt.title("Daily COVID-19 Deaths in India (2020-2022)")
plt.xlabel("Date")
plt.ylabel("Daily Deaths")
plt.tight_layout()
plt.savefig(r"C:\Users\Padma shree jena\Desktop\PadduDS_Journey\04_capstone\covid_dashboard\daily_deaths.png")
plt.show()
print("Chart 2 saved!!")

# Chart 3 - Active vs Recovered
plt.figure(figsize=(14,6))
plt.plot(df["Date"], df["Active_Cases"], color="orange", label="Active Cases")
plt.plot(df["Date"], df["Total_Recovered"], color="green", label="Recovered")
plt.title("Active Cases vs Recovered (2020-2022)")
plt.xlabel("Date")
plt.ylabel("Count")
plt.legend()
plt.tight_layout()
plt.savefig(r"C:\Users\Padma shree jena\Desktop\PadduDS_Journey\04_capstone\covid_dashboard\active_vs_recovered.png")
plt.show()
print("Chart 3 saved!!")

# Chart 4 - Monthly cases bar
monthly["Daily_Cases"].plot(kind="bar", color="purple", figsize=(14,6))
plt.title("Monthly COVID-19 Cases in India")
plt.xlabel("Month")
plt.ylabel("Total Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(r"C:\Users\Padma shree jena\Desktop\PadduDS_Journey\04_capstone\covid_dashboard\monthly_cases.png")
plt.show()
print("Chart 4 saved!!")

print("\nCOVID dashboard complete!!")