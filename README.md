# TiffinBox platform

Home-cooked tiffins, delivered. This is a practice repository for a GitHub Actions course. The company is fictional.

| Folder | What it is |
|---|---|
| `menu-api/` | FastAPI service that serves the menu. Needs `KITCHEN_NAME`. |
| `order-worker/` | Background worker. Needs `KITCHEN_ID`. |
| `reports/` | Daily sales report, a batch job that runs once and exits. |
Orders close at 9 pm.

