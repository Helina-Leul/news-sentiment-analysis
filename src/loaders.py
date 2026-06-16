import pandas as pd
def load_news(path):
    df = pd.read_csv(path, parse_dates=["date"])
    df["date_only"] = df["date"].dt.date
    df["headline_len"] = df["headline"].str.len()
    return df
def load_prices(path):
    df = pd.read_csv(path, parse_dates=["Date"])
    df["date_only"] = df["Date"].dt.date
    return df
