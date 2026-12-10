"""TiffinBox order worker — pretends to process orders for one kitchen."""
import os
import time

kitchen = os.environ["KITCHEN_ID"]
batch = int(os.environ.get("BATCH_SIZE", "5"))

print(f"Order worker started for kitchen {kitchen} (batch size {batch})", flush=True)
processed = 0
while True:
    processed += batch
    print(f"[{kitchen}] processed {processed} orders", flush=True)
    time.sleep(5)
