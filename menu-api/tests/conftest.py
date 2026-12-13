"""Test setup: give the app the setting it needs before any test imports it."""
import os

os.environ.setdefault("KITCHEN_NAME", "Test Kitchen")
