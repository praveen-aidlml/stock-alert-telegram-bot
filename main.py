# main.py
from __future__ import annotations
from datetime import datetime
from typing import Optional

from config_loader import load_watchlist, WatchItem
from prices import get_last_price_and_change
from news import get_recent_news
from notify import send_telegram_message

def check_condition(
    item: WatchItem,
    last_price: Optional[float],
    pct_change: Optional[float],
) -> bool:
    if last_price is None:
        return False

    d = item.direction
    thr = item.threshold

    if d == "above":
        return last_price >= thr
    elif d == "below":
        return last_price <= thr
    elif d == "percent_up":
        if pct_change is None:
            return False
        return pct_change >= thr
    else:
        # Unknown direction, ignore
        return False

def format_message(
    item: WatchItem,
    last_price: float,
    pct_change: Optional[float],
    news_list,
) -> str:
    lines = []
    lines.append(f"🚨 *Price Alert*: `{item.ticker}`")
    lines.append("")
    lines.append(f"*Direction*: `{item.direction}`")
    lines.append(f"*Threshold*: `{item.threshold}`")
    lines.append(f"*Current Price*: `{round(last_price, 2)}`")

    if pct_change is not None:
        lines.append(f"*1D Change*: `{round(pct_change, 2)}%`")

    if item.notes:
        lines.append(f"*Notes*: {item.notes}")

    lines.append("")

    if news_list:
        lines.append("📰 *Last 7 days news:*")
        for i, (headline, url) in enumerate(news_list, start=1):
            # Escape brackets in headline for Markdown
            clean_headline = headline.replace("[", "(").replace("]", ")")
            lines.append(f"{i}. [{clean_headline}]({url})")
    else:
        lines.append("_No recent news found or news API not configured._")

    lines.append("")
    lines.append(f"_Time_: `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`")

    return "\n".join(lines)

def main():
    items = load_watchlist()
    for item in items:
        last_price, pct_change = get_last_price_and_change(item.ticker)
        if not check_condition(item, last_price, pct_change):
            continue

        news_list = get_recent_news(item.ticker, days=7, limit=5)
        msg = format_message(item, last_price, pct_change, news_list)
        send_telegram_message(msg)

if __name__ == "__main__":
    main()

