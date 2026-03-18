from load import load_ticker_data
from dotenv import load_dotenv
from sqlalchemy import create_engine
import os

load_dotenv()

def save_to_db(tickers: list, start_date: str, end_date: str) -> None:
    """
    Save ticker data into postgres db
    """

    engine = create_engine(os.getenv('DB_URL'))
    ticker_map = load_ticker_data(tickers, start_date, end_date)

    for ticker, df in ticker_map.items():
        df.to_sql(
            name=ticker,
            con=engine,
            if_exists="replace",
            index=True,
        )
    
    engine.dispose()

save_to_db(['QQQ', 'SPY', 'EFA', 'TLT', 'GLD', 'VNQ', 'VIXY'], start_date='2016-01-01', end_date='2026-01-01')

    