# 饮品点餐与推荐系统

一个奶茶店全栈演示项目：**Flask 管理后台**（关联规则商品推荐、用户分群、经营看板）+ **微信小程序**点餐端。

[English README → README.md](README.md) · [在线演示](https://jacquelyn.pythonanywhere.com/)（账号 `admin` / 密码 `admin`，仅演示数据） · [视频演示](VideoDemo-compressed.mp4)

> 本项目完成于我在中国攻读大数据工程技术专业期间，因此系统界面文案以中文为主。

## 功能模块

| 模块 | 说明 |
| --- | --- |
| **商品推荐（黄金搭配）** | 挖掘经常一起购买的商品。一张订单 = 一个篮子（最近 180 天），用支持度、置信度、提升度评估规则，并分为 L1-L4 四个等级（套餐设计、智能推荐、陈列优化、探索观察）。 |
| **用户分群** | 基于 RFM（最近一次消费、消费频次、消费金额）使用 K-Means（scikit-learn）分为 5 个群体，并展示两个时期之间的群体迁移。 |
| **经营看板** | 营收与订单趋势、门店对比、按小时的实时销售、用户画像统计。 |
| **下单流程** | 微信小程序：浏览菜单、加入购物车、结算、查看历史订单；后端 API 与管理后台同属一个 Flask 应用。 |

## 技术栈

Python · Flask · SQLite（演示用；`sql/` 中附有 MySQL 建表脚本）· NumPy · scikit-learn · Faker · Chart.js · 微信小程序（JavaScript）

## 快速启动

```bash
cd backend
pip install -r requirements.txt
python seed_sqlite.py     # 生成 backend/data/tea_shop.db（合成演示数据）
python app.py
```

浏览器打开 <http://localhost:5000>，使用 `admin` / `admin` 登录。

**小程序：** 用微信开发者工具导入 `weapp` 目录。默认请求 `http://127.0.0.1:5000`，可在 `weapp/utils/api.js` 中修改 `BASE_URL`。

## 页面截图

| 数据看板 | 黄金搭配推荐 |
| --- | --- |
| ![数据看板](img/Flask/Dashboard.png) | ![黄金搭配推荐](img/Flask/GoldMatch1.png) |

| 用户分群 | 实时销售 |
| --- | --- |
| ![用户分群](img/Flask/UserSegmentation.png) | ![实时销售](img/Flask/RealtimeSales1.png) |

| 小程序：商品页 | 小程序：下单页 |
| --- | --- |
| ![商品页](img/Miniapp/ProductPage.jpg) | ![下单页](img/Miniapp/OrderPage.jpg) |

更多截图见 [`img/Flask`](img/Flask)（后台）和 [`img/Miniapp`](img/Miniapp)（小程序）。数据库设计见 [`docs/er-diagram.png`](docs/er-diagram.png)。

## 项目结构

```
backend/   Flask 后端：管理页面、推荐与聚类服务、小程序 API
weapp/     微信小程序前端
sql/       MySQL 建表脚本
docs/      ER 图
img/       页面截图
```

## 说明

- **所有数据均为合成数据。** 用户、电话、地址和订单由 Faker 与随机选择生成（`backend/seed_data.py`），不含任何真实客户数据。
- 推荐服务是为本项目编写的基于商品对（1 项集与 2 项集）的简化实现。由于演示订单是随机生成的，规则结果用于展示流程，并不代表真实购买行为。
- 后台账号 `admin` / `admin` 为演示用硬编码，正式部署前请修改。
