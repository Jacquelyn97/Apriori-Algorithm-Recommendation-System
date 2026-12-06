# Beverage Ordering & Recommendation System

A full-stack demo for a bubble-tea shop: a **Flask admin dashboard** with association-rule product recommendations and customer segmentation, plus a **WeChat Mini Program** for ordering.

[简体中文说明 → README.zh-CN.md](README.zh-CN.md) · [Live demo](https://jacquelyn.pythonanywhere.com/) (login: `admin` / `admin`, demo data only) · [Video demo](VideoDemo-compressed.mp4)

> Built during my Big Data Engineering degree in China, so the UI text is mostly Chinese. Each screenshot below explains what the page does.

## What it does

| Module | Description |
| --- | --- |
| **Product recommendation** | Mines items that are bought together. Each order is one basket (last 180 days); rules are scored by support, confidence and lift and graded L1-L4 (bundle design, smart recommendation, display layout, exploration). |
| **Customer segmentation** | RFM features (recency, frequency, monetary) grouped into 5 segments with K-Means (scikit-learn), plus segment migration between two periods. |
| **Business dashboard** | Revenue and order trends, store comparison, real-time sales by hour, customer profile statistics. |
| **Ordering flow** | WeChat Mini Program: browse the menu, add to cart, check out, view order history. Backed by a REST API in the same Flask app. |

## Tech stack

Python · Flask · SQLite (demo; a MySQL schema is in `sql/`) · NumPy · scikit-learn · Faker · Chart.js · WeChat Mini Program (JavaScript)

## Quick start

```bash
cd backend
pip install -r requirements.txt
python seed_sqlite.py     # creates backend/data/tea_shop.db with synthetic demo data
python app.py
```

Open <http://localhost:5000> and log in with `admin` / `admin`.

**Mini Program:** open the `weapp` folder in WeChat DevTools. It calls `http://127.0.0.1:5000` by default (change `BASE_URL` in `weapp/utils/api.js`).

## Screenshots

| Dashboard | Product recommendation |
| --- | --- |
| ![Dashboard](img/Flask/Dashboard.png) | ![Gold Match recommendation](img/Flask/GoldMatch1.png) |

| Customer segmentation | Real-time sales |
| --- | --- |
| ![User segmentation](img/Flask/UserSegmentation.png) | ![Real-time sales](img/Flask/RealtimeSales1.png) |

| Mini Program: menu | Mini Program: order |
| --- | --- |
| ![Menu](img/Miniapp/ProductPage.jpg) | ![Order](img/Miniapp/OrderPage.jpg) |

More images are in [`img/Flask`](img/Flask) (admin) and [`img/Miniapp`](img/Miniapp) (mini program). The database design is in [`docs/er-diagram.png`](docs/er-diagram.png).

## Project structure

```
backend/   Flask app: admin pages, recommendation + clustering services, mini program API
weapp/     WeChat Mini Program client
sql/       MySQL schema script
docs/      ER diagram
img/       Screenshots
```

## Notes

- **All data is synthetic.** Users, phone numbers, addresses and orders are generated with Faker and random choices (`backend/seed_data.py`); there is no real customer data.
- The recommendation service is a simple pair-based implementation (1- and 2-item sets) written for this project. Because the demo baskets are random, the rules show how the pipeline works, not real buying behaviour.
- The admin login (`admin` / `admin`) is hard-coded for the demo. Change it before any real deployment, and set a random `SECRET_KEY` environment variable (it falls back to `"dev"` locally).
