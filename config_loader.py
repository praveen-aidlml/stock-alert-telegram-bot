# config_loader.py
import csv
from dataclasses import dataclass
from typing import List

@dataclass
class WatchItem:
    ticker: str
    direction: str
    threshold: float
    notes: str

def load_watchlist(path: str = "watchlist.csv") -> List[WatchItem]:
    items: List[WatchItem] = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            ticker = row["ticker"].strip()
            direction = row["direction"].strip().lower()
            threshold = float(row["threshold"])
            notes = row.get("notes", "").strip()
            items.append(WatchItem(ticker, direction, threshold, notes))
    return items

