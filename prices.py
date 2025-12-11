# prices.py
from __future__ import annotations
import yfinance as yf
from typing import Optional, Tuple

def get_last_price_and_change(ticker: str) -> Tuple[Optional[float], Optional[float]]:
    """
    Returns (last_price, percent_change_vs_prev_close).
    percent_change is None if cannot compute.
    """
    t = yf.Ticker(ticker)
    hist = t.history(period="2d", interval="1d")

    if hist.empty or "Close" not in hist.columns:
        return None, None

    closes = hist["Close"].tolist()
    if len(closes) == 1:
        last_close = closes[0]
        return float(last_close), None

    prev_close, last_close = closes[-2], closes[-1]

    if prev_close == 0:
        pct_change = None
    else:
        pct_change = (last_close - prev_close) / prev_close * 100.0

    return float(last_close), (float(pct_change) if pct_change is not None else None)

