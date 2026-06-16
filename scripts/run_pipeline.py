"""End-to-end pipeline: load, score, correlate."""
import argparse, pandas as pd
from src.loaders import load_news, load_prices
from src.sentiment import polarity
from src.stats import daily_return, pearson
def main(news_path, prices_path):
    news = load_news(news_path); prices = load_prices(prices_path)
    news["sent"] = news["headline"].apply(polarity)
    ds = news.groupby(["stock","date_only"])["sent"].mean().reset_index()
    prices["ret"] = prices.groupby("ticker")["Close"].pct_change()*100
    m = ds.merge(prices[["ticker","date_only","ret"]],
                 left_on=["stock","date_only"], right_on=["ticker","date_only"]).dropna()
    print("Pearson r:", round(pearson(m["sent"], m["ret"]),4))
if __name__=="__main__":
    a=argparse.ArgumentParser(); a.add_argument("--news"); a.add_argument("--prices")
    x=a.parse_args(); main(x.news, x.prices)
