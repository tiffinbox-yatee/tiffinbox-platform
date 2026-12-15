"""TiffinBox daily sales report — a batch job: runs once, prints, exits.

v2 (data team): optional settings, all read from environment variables
  KITCHEN      one kitchen ID such as BLR-01, or "all" (default)
  REPORT_DATE  date to print in the header (default: today, UTC)
  ORDERS_CSV   path to the orders file
"""
import datetime
import os
import sys

import pandas as pd

VERSION = "v2"
DATA = os.environ.get("ORDERS_CSV", "data/orders_sample.csv")
KITCHEN = os.environ.get("KITCHEN") or "all"
REPORT_DATE = os.environ.get("REPORT_DATE") or datetime.date.today().isoformat()

df = pd.read_csv(DATA)
if KITCHEN != "all":
    if KITCHEN not in set(df["kitchen"]):
        raise SystemExit(f"Unknown kitchen {KITCHEN!r}. Known: {sorted(df['kitchen'].unique())}")
    df = df[df["kitchen"] == KITCHEN]

print(f"TiffinBox daily report {VERSION} for {REPORT_DATE}, kitchen: {KITCHEN}")
print(f"{len(df)} orders from {df['kitchen'].nunique()} kitchens")
print()
summary = (
    df.groupby("item")["price"]
    .agg(orders="count", revenue="sum")
    .sort_values("revenue", ascending=False)
)
print(summary.to_string())
print()
print(f"Total revenue: Rs {df['price'].sum()}")
