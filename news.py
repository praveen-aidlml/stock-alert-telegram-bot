# news.py
import os
import requests
from datetime import datetime, timedelta
from typing import List, Tuple

FINNHUB_API_KEY = os.environ.get("FINNHUB_API_KEY")

BASE_URL = "https://finnhub.io/api/v1"

def get_recent_news(ticker: str, days: int = 7, limit: int = 5) -> List[Tuple[str, str]]:
    """
    Returns list of (headline, url) for last `days` days for the ticker.
    If API key is missing or request fails, returns [] instead of raising.
    """
    if not FINNHUB_API_KEY:
        print("[news] FINNHUB_API_KEY not set, skipping news.")
        return []

    to_date = datetime.utcnow()
    from_date = to_date - timedelta(days=days)

    params = {
        "symbol": ticker,
        "from": from_date.strftime("%Y-%m-%d"),
        "to": to_date.strftime("%Y-%m-%d"),
        "token": FINNHUB_API_KEY,
    }

    url = f"{BASE_URL}/company-news"

    try:
        resp = requests.get(url, params=params, timeout=10)
        # Handle auth / plan errors gracefully
        if resp.status_code in (401, 403):
            print(f"[news] Finnhub auth/plan error {resp.status_code}: {resp.text}")
            return []

        resp.raise_for_status()
    except requests.RequestException as e:
        print(f"[news] Error fetching news for {ticker}: {e}")
        return []

    data = resp.json()
    articles: List[Tuple[str, str]] = []

    for item in data:
        headline = item.get("headline")
        link = item.get("url")
        if headline and link:
            articles.append((headline, link))
        if len(articles) >= limit:
            break

    return articles

