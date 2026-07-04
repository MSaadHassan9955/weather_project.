import pandas as pd


def transform_forecast_weather(forecast: list) -> pd.DataFrame:
    """Convert the raw extracted forecast list into a DataFrame with a proper
    datetime column, ready to be consumed by the analysis/plots functions."""
    df = pd.DataFrame(forecast)
    df["time"] = pd.to_datetime(df["time"])
    df = df.sort_values("time").reset_index(drop=True)
    return df
