"""TiffinBox Menu API v0.1.0 — now on FastAPI."""
import os
import sys

from fastapi import FastAPI

# Required config: the app refuses to start without it.
KITCHEN_NAME = os.environ["KITCHEN_NAME"]

app = FastAPI(title="TiffinBox Menu API", version="0.1.0")

MENU = [
    {"id": 1, "name": "Rajma Chawal Tiffin", "price": 140},
    {"id": 2, "name": "Paneer Butter Masala + 3 Rotis", "price": 180},
    {"id": 3, "name": "Masala Dosa Combo", "price": 120},
    {"id": 4, "name": "Curd Rice Tiffin", "price": 90},
    {"id": 5, "name": "Idli Sambar Tiffin", "price": 80}
]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/menu")
def menu():
    return {"kitchen": KITCHEN_NAME, "items": MENU}
