from sqlalchemy import create_engine
import os
import requests
import pandas as pd
from datetime import datetime, timezone
from dotenv import load_dotenv
from apscheduler.schedulers.blocking import BlockingScheduler

# --- Load environment variables ---
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DB_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DB_URL)

# --- Data Fetching and Saving Functions (without error handling) ---
def fetch_prices():
    url = "https://api.binance.com/api/v3/ticker/price"
    data = requests.get(url).json()
    price = pd.DataFrame(data)
    price['event_time'] = datetime.now(timezone.utc)
    return price

def fetch_24hr():
    url = "https://api.binance.com/api/v3/ticker/24hr"
    data = requests.get(url).json()
    ticker_stats = pd.DataFrame(data)
    ticker_stats['event_time'] = datetime.now(timezone.utc)
    return ticker_stats

def fetch_order_book(symbol="BTCUSDT"):
    url = f"https://api.binance.com/api/v3/depth?symbol={symbol}&limit=5"
    data = requests.get(url).json()
    bids = pd.DataFrame(data['bids'], columns=['price', 'qty'])
    bids['side'] = 'bid'
    asks = pd.DataFrame(data['asks'], columns=['price', 'qty'])
    asks['side'] = 'ask'
    order_book = pd.concat([bids, asks], ignore_index=True)
    order_book['symbol'] = symbol
    order_book['event_time'] = datetime.now(timezone.utc)
    return order_book

def fetch_trades(symbol="ETHUSDT"):
    url = f"https://api.binance.com/api/v3/trades?symbol={symbol}&limit=10"
    data = requests.get(url).json()
    recent_trades = pd.DataFrame(data)
    recent_trades['event_time'] = datetime.now(timezone.utc)
    return recent_trades

def fetch_klines(symbol="BTCUSDT", interval="1m", limit=5):
    url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval={interval}&limit={limit}"
    data = requests.get(url).json()
    columns = [
        "open_time", "open_price", "high_price", "low_price", "close_price",
        "volume", "close_time", "quote_asset_volume",
        "num_trades", "taker_buy_base", "taker_buy_quote", "ignore"
    ]
    klines = pd.DataFrame(data, columns=columns)
    klines["open_time"] = pd.to_datetime(klines["open_time"], unit="ms", utc=True)
    klines["close_time"] = pd.to_datetime(klines["close_time"], unit="ms", utc=True)
    klines["symbol"] = symbol
    klines["event_time"] = datetime.now(timezone.utc)
    return klines

def save_to_postgres(df: pd.DataFrame, table_name: str):
    df.to_sql(table_name, engine, if_exists="append", index=False)
    print(f"Saved {len(df)} rows to {table_name}")

def etl_pipeline():
    """Combines all ETL functions into a single pipeline."""
    print(f"--- Running ETL pipeline at {datetime.now(timezone.utc)} ---")
    
    prices = fetch_prices()
    save_to_postgres(prices, "prices")

    ticker_stats = fetch_24hr()
    save_to_postgres(ticker_stats, "ticker_24hr")

    order_book = fetch_order_book()
    save_to_postgres(order_book, "order_book")

    trades = fetch_trades()
    save_to_postgres(trades, "trades")

    klines = fetch_klines()
    save_to_postgres(klines, "klines")

# --- Scheduler Setup ---
if __name__ == "__main__":
    scheduler = BlockingScheduler()
    scheduler.add_job(etl_pipeline, 'interval', minutes=5)
    print("--- Starting scheduler. Press Ctrl+C to exit. ---")
    scheduler.start()