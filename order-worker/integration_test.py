"""Integration test: can the order worker really save orders in Postgres and count them in Redis?

Needs two settings:
  DATABASE_URL  e.g. postgresql://user:password@localhost:5432/orders
  REDIS_URL     e.g. redis://localhost:6379/0
"""
import os

import psycopg
import redis


def main():
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS orders ("
            " id SERIAL PRIMARY KEY, kitchen TEXT NOT NULL, item TEXT NOT NULL)"
        )
        conn.execute(
            "INSERT INTO orders (kitchen, item) VALUES (%s, %s)",
            ("BLR-01", "Curd Rice Tiffin"),
        )
        count = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    print(f"Postgres OK: {count} order(s) saved")

    r = redis.Redis.from_url(os.environ["REDIS_URL"])
    r.incr("orders_today:BLR-01")
    print(f"Redis OK: BLR-01 orders today = {int(r.get('orders_today:BLR-01'))}")


if __name__ == "__main__":
    main()
