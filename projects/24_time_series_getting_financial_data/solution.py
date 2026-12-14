from pathlib import Path
import sys
import os
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import numpy as np
import pandas as pd
from common.data_utils import heading

heading("Project 24 — Time Series: Getting Financial Data")
start = pd.Timestamp("2015-01-01")
end = pd.Timestamp.today().normalize()
api_key = os.getenv("ALPHAVANTAGE_API_KEY")


def demo_stock_frames():
    """Clearly labelled synthetic frames for testing the transformation steps offline."""
    rng = np.random.default_rng(24)
    dates = pd.date_range("2015-01-02", periods=12, freq="B")
    frames = {}
    for ticker in ["AAPL", "TSLA", "IBM", "MSFT"]:
        frames[ticker] = pd.DataFrame({
            "close": np.round(rng.uniform(50, 180, len(dates)), 2),
            "volume": rng.integers(1_000_000, 8_000_000, len(dates)),
        }, index=dates)
    return frames


def prepare_stock_data(stock_frames):
    prepared = []
    for ticker, frame in stock_frames.items():
        item = frame.copy()
        item.index = pd.to_datetime(item.index)
        item.index.name = "date"
        item["stock"] = ticker
        prepared.append(item)
    combined = pd.concat(prepared).set_index("stock", append=True).swaplevel().sort_index()
    return combined

if api_key:
    try:
        from pandas_datareader import data as web
        frames = {ticker: web.DataReader(ticker, "av-daily", start, end, api_key=api_key)
                  for ticker in ["AAPL", "TSLA", "IBM", "MSFT"]}
        print("Retrieved live daily data from Alpha Vantage.")
    except Exception as exc:
        print("Live data request failed; using a clearly labelled offline demo:", exc)
        frames = demo_stock_frames()
else:
    print("ALPHAVANTAGE_API_KEY is not set. Using synthetic demo rows only; no real market data is represented.")
    frames = demo_stock_frames()

df = prepare_stock_data(frames)
print("\nCombined multi-index DataFrame:\n", df.head(12))
vol = df["volume"].unstack("stock")
weekly_volume = vol.resample("W").sum()
print("\nWeekly volume totals:\n", weekly_volume.head())
volume_2015 = vol.loc["2015"].sum() if not vol.loc["2015"].empty else pd.Series(dtype="int64")
print("\nVolume traded during 2015 by ticker:\n", volume_2015)
