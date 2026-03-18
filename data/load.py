import yfinance as yf
import pandas as pd
import os

DEBUG = True

def load_ticker_data(tickers: list, start_date: str, end_date: str) -> dict[str, pd.DataFrame]:
    """
    Our goal is to load the OHLCV data from the last 10 years of a set of given tickers.
    We will then save this data in a SQLite table to be used for later on.
    This function returns a map of ticker symbols to their ticker objects.
    """  

    raw = yf.download(
        tickers=tickers,
        start=start_date,
        end=end_date,
        interval='1d',
        auto_adjust=True,
        progress=DEBUG,
    )

    ticker_map = {}

    for t in tickers:
        df = raw.xs(t, axis=1, level=1)
        df = df.dropna(how="all")
        ticker_map[t] = df
    
    return ticker_map
