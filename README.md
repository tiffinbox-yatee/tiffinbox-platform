# TiffinBox platform

[![Menu API pipeline](https://github.com/tiffinbox-yatee/tiffinbox-platform/actions/workflows/pipeline.yml/badge.svg?branch=main)](https://github.com/tiffinbox-yatee/tiffinbox-platform/actions/workflows/pipeline.yml)
[![Reports pipeline](https://github.com/tiffinbox-yatee/tiffinbox-platform/actions/workflows/reports-pipeline.yml/badge.svg?branch=main)](https://github.com/tiffinbox-yatee/tiffinbox-platform/actions/workflows/reports-pipeline.yml)
Home-cooked tiffins, delivered. This is a practice repository for a GitHub Actions course. The company is fictional.

| Folder          | What it is                                                  |
| --------------- | ----------------------------------------------------------- |
| `menu-api/`     | FastAPI service that serves the menu. Needs `KITCHEN_NAME`. |
| `order-worker/` | Background worker. Needs `KITCHEN_ID`.                      |
| `reports/`      | Daily sales report, a batch job that runs once and exits.   |

Orders close at 9 pm.
