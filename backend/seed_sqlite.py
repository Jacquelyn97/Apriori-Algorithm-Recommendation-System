"""
Fill the local SQLite demo database with synthetic data.
用 Faker 生成的演示数据填充本地 SQLite 数据库。

Usage / 用法 (run inside the backend folder / 在 backend 目录下执行):
    python seed_sqlite.py

The database file is created at backend/data/tea_shop.db
(set the SQLITE_PATH environment variable to use another location).
Every user, phone number, address and order is generated randomly - no real customer data.
"""
import seed_data
from db import get_conn

# seed_data.py was written for MySQL; point it at the SQLite connection instead.
seed_data.get_conn = get_conn

RECENT_DAYS = 90  # extra recent orders so the 7/30/90-day charts and Apriori rules have data


if __name__ == "__main__":
    seed_data.main()  # stores, products, users, historical orders

    conn = get_conn()
    try:
        print(f"Adding {RECENT_DAYS} days of recent orders...")
        seed_data.seed_recent_boost(conn, days=RECENT_DAYS)
        print("Recent orders added.")
    finally:
        conn.close()
