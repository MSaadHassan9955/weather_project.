"""
Plotting helpers for the Weather Dashboard.

Each function returns a matplotlib Figure so app.py can render it with
st.pyplot(). Keeping these separate from app.py makes them independently
testable and reusable.
"""

import matplotlib.pyplot as plt
import pandas as pd


def plot_temp_vs_feels_like(current: dict):
    """Bar chart: actual temperature vs feels-like temperature."""
    fig, ax = plt.subplots(figsize=(4, 3.5))
    labels = ["Temperature", "Feels Like"]
    values = [current["temperature"], current["feels_like"]]
    bars = ax.bar(labels, values, color=["#1CB5E0", "#FF7F50"])
    ax.set_ylabel("°C")
    ax.set_title("Temperature vs Feels-Like")
    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, val, f"{val:.1f}°C",
                 ha="center", va="bottom", fontsize=9)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    return fig


def plot_temperature_trend(forecast_df: pd.DataFrame):
    """Line chart: temperature trend across the forecast horizon (hourly/3-hourly)."""
    fig, ax = plt.subplots(figsize=(9, 3))
    ax.plot(forecast_df["time"], forecast_df["temp"], marker="o", color="#1f77b4")
    ax.set_title("Temperature Trend (Forecast)")
    ax.set_ylabel("°C")
    ax.tick_params(axis="x", labelrotation=45, labelsize=9)
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()
    return fig


def plot_humidity_donut(humidity: float):
    """Donut chart: humidity vs remaining air percentage."""
    fig, ax = plt.subplots(figsize=(3.5, 3.5))
    ax.pie(
        [humidity, 100 - humidity],
        labels=["Humidity", "Remaining Air"],
        autopct="%1.0f%%",
        colors=["#1CB5E0", "#d3d3d3"],
        startangle=90,
        wedgeprops={"width": 0.4},
    )
    ax.set_title("Humidity")
    return fig


def plot_wind_speed_comparison(forecast_df: pd.DataFrame):
    """Bar chart: average wind speed per forecast day, for day-to-day comparison."""
    df = forecast_df.copy()
    df["date"] = df["time"].dt.date
    daily_avg_wind = df.groupby("date")["windspeed"].mean()

    fig, ax = plt.subplots(figsize=(9, 3))
    ax.bar([str(d) for d in daily_avg_wind.index], daily_avg_wind.values, color="#ff7f0e")
    ax.set_title("Wind Speed Comparison (Daily Average)")
    ax.set_ylabel("m/s")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    fig.tight_layout()
    return fig


def plot_5day_forecast(forecast_df: pd.DataFrame):
    """Line chart: 5-day forecast using daily min/avg/max temperature."""
    df = forecast_df.copy()
    df["date"] = df["time"].dt.date
    daily = df.groupby("date")["temp"].agg(["min", "mean", "max"])

    fig, ax = plt.subplots(figsize=(9, 3.5))
    ax.plot(daily.index.astype(str), daily["mean"], marker="o", label="Avg", color="#2ca02c")
    ax.fill_between(
        range(len(daily)), daily["min"], daily["max"],
        alpha=0.2, color="#2ca02c", label="Min-Max range"
    )
    ax.set_title("5-Day Temperature Forecast")
    ax.set_ylabel("°C")
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.4)
    fig.tight_layout()
    return fig
