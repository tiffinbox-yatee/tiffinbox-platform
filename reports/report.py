"""TiffinBox daily sales report — a batch job: runs once, prints, exits."""
import os

import pandas as pd

VERSION = "v1"
DATA = os.environ.get("ORDERS_CSV", "data/orders_sample.csv")

df = pd.read_csv(DATA)
print(f"TiffinBox daily report {VERSION} — {len(df)} orders from {df['kitchen'].nunique()} kitchens")
print()
summary = (
    df.groupby("item")["price"]
    .agg(orders="count", revenue="sum")
    .sort_values("revenue", ascending=False)
)
print(summary.to_string())
print()
print(f"Total revenue: Rs {df['price'].sum()}")
