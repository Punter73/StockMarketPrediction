import yfinance as yf
import pandas as pd
import yaml
from pathlib import Path

DATA_DIR = Path("data/raw")

def load_config():
    with open("config/tickers.yaml", "r") as f:
        return yaml.safe_load(f)

def fetch(symbol, start, end):
    df = yf.download(
        symbol,
        start=start,
        end=end,
        auto_adjust=False,
        progress=False
    )
    return df

def save(df, category, name):
    path = DATA_DIR / category
    path.mkdir(parents=True, exist_ok=True)
    df.to_csv(path / f"{name}.csv")

def main():
    cfg = load_config()
    start, end = cfg["date_range"].values()

    stock_df = fetch(cfg["stock"]["symbol"], start, end)
    index_df = fetch(cfg["index"]["symbol"], start, end)
    vix_df   = fetch(cfg["volatility"]["symbol"], start, end)

    save(stock_df, "stock", "stock_raw")
    save(index_df, "index", "index_raw")
    save(vix_df, "volatility", "vix_raw")

if __name__ == "__main__":
    main()
