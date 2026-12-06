# Backend (Flask)

Admin dashboard, recommendation and clustering services, and the REST API used by the WeChat Mini Program.
管理后台、推荐与聚类服务，以及微信小程序使用的 REST API。

## Run / 运行

```bash
pip install -r requirements.txt
python seed_sqlite.py   # creates data/tea_shop.db with synthetic demo data / 生成合成演示数据
python app.py
```

- Admin: <http://localhost:5000> (login `admin` / `admin`) / 管理后台
- Mini Program API: `http://localhost:5000/api/...` / 小程序 API

## Database / 数据库

- The app uses **SQLite** by default. `db.py` creates the tables automatically and translates the MySQL-style queries used in the code.
  默认使用 **SQLite**，`db.py` 会自动建表，并兼容代码中的 MySQL 风格查询。
- Set `SQLITE_PATH` to store the database file somewhere else. / 通过环境变量 `SQLITE_PATH` 修改数据库文件位置。
- `../sql/create_tea_shop.sql` is a MySQL version of the schema for reference. / MySQL 版本的建表脚本，仅供参考。
- `seed_data.py` generates random users and orders with Faker; `seed_today_orders.py` adds a day of new orders. / 使用 Faker 生成随机用户与订单。

## Layout / 目录

```
app.py                 app factory, login check
blueprints/            dashboard, gold_match, segmentation, realtime_sales, customer_profile, miniapp_api
services/apriori.py    pair-based association rules (support / confidence / lift)
services/clustering.py RFM + K-Means customer segmentation
templates/             admin pages
```
