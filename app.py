from __future__ import annotations

import sqlite3
from datetime import datetime
from pathlib import Path

from flask import Flask, g, redirect, render_template, request, url_for

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "store.db"

app = Flask(__name__)


def get_db() -> sqlite3.Connection:
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_: object) -> None:
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db() -> None:
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            sku TEXT NOT NULL UNIQUE,
            brand TEXT,
            cost_price REAL NOT NULL,
            sale_price REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            channel TEXT NOT NULL,
            customer_name TEXT NOT NULL,
            customer_contact TEXT,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            status TEXT NOT NULL,
            notes TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            unit_sale_price REAL NOT NULL,
            unit_cost_price REAL NOT NULL,
            channel TEXT NOT NULL,
            sale_date TEXT NOT NULL,
            notes TEXT,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
        """
    )

    db.commit()
    db.close()


def fetch_dashboard_data() -> dict:
    db = get_db()

    products = db.execute(
        "SELECT * FROM products ORDER BY created_at DESC"
    ).fetchall()

    orders = db.execute(
        """
        SELECT o.*, p.name AS product_name
        FROM orders o
        JOIN products p ON p.id = o.product_id
        ORDER BY o.created_at DESC
        """
    ).fetchall()

    sales = db.execute(
        """
        SELECT s.*, p.name AS product_name,
               (s.unit_sale_price - s.unit_cost_price) * s.quantity AS gross_profit
        FROM sales s
        JOIN products p ON p.id = s.product_id
        ORDER BY s.sale_date DESC
        """
    ).fetchall()

    metrics = db.execute(
        """
        SELECT
            COALESCE(SUM(stock), 0) AS total_stock,
            COALESCE(SUM(cost_price * stock), 0) AS inventory_cost,
            COALESCE((SELECT SUM(quantity * unit_sale_price) FROM sales), 0) AS total_sales,
            COALESCE((SELECT SUM((unit_sale_price - unit_cost_price) * quantity) FROM sales), 0) AS total_profit,
            COALESCE((SELECT COUNT(*) FROM orders WHERE status = 'pendiente'), 0) AS pending_orders
        FROM products
        """
    ).fetchone()

    return {
        "products": products,
        "orders": orders,
        "sales": sales,
        "metrics": metrics,
    }


@app.route("/")
def dashboard():
    return render_template("dashboard.html", **fetch_dashboard_data())


@app.post("/products")
def create_product():
    db = get_db()
    payload = {
        "name": request.form["name"].strip(),
        "sku": request.form["sku"].strip().upper(),
        "brand": request.form.get("brand", "").strip(),
        "cost_price": float(request.form["cost_price"]),
        "sale_price": float(request.form["sale_price"]),
        "stock": int(request.form["stock"]),
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }

    db.execute(
        """
        INSERT INTO products (name, sku, brand, cost_price, sale_price, stock, created_at)
        VALUES (:name, :sku, :brand, :cost_price, :sale_price, :stock, :created_at)
        """,
        payload,
    )
    db.commit()
    return redirect(url_for("dashboard"))


@app.post("/orders")
def create_order():
    db = get_db()
    payload = {
        "channel": request.form["channel"],
        "customer_name": request.form["customer_name"].strip(),
        "customer_contact": request.form.get("customer_contact", "").strip(),
        "product_id": int(request.form["product_id"]),
        "quantity": int(request.form["quantity"]),
        "status": "pendiente",
        "notes": request.form.get("notes", "").strip(),
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }

    db.execute(
        """
        INSERT INTO orders (channel, customer_name, customer_contact, product_id, quantity, status, notes, created_at)
        VALUES (:channel, :customer_name, :customer_contact, :product_id, :quantity, :status, :notes, :created_at)
        """,
        payload,
    )
    db.commit()
    return redirect(url_for("dashboard"))


@app.post("/sales")
def create_sale():
    db = get_db()
    product_id = int(request.form["product_id"])
    quantity = int(request.form["quantity"])
    channel = request.form["channel"]

    product = db.execute(
        "SELECT id, stock, cost_price, sale_price FROM products WHERE id = ?",
        (product_id,),
    ).fetchone()

    if product is None or product["stock"] < quantity:
        return redirect(url_for("dashboard"))

    unit_sale_price = float(request.form.get("unit_sale_price") or product["sale_price"])

    db.execute(
        """
        INSERT INTO sales (product_id, quantity, unit_sale_price, unit_cost_price, channel, sale_date, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            product_id,
            quantity,
            unit_sale_price,
            product["cost_price"],
            channel,
            datetime.now().isoformat(timespec="seconds"),
            request.form.get("notes", "").strip(),
        ),
    )

    db.execute(
        "UPDATE products SET stock = stock - ? WHERE id = ?",
        (quantity, product_id),
    )
    db.commit()
    return redirect(url_for("dashboard"))


@app.post("/orders/<int:order_id>/complete")
def complete_order(order_id: int):
    db = get_db()
    order = db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if order is None:
        return redirect(url_for("dashboard"))

    product = db.execute(
        "SELECT id, stock, cost_price, sale_price FROM products WHERE id = ?",
        (order["product_id"],),
    ).fetchone()

    if product is None or product["stock"] < order["quantity"]:
        return redirect(url_for("dashboard"))

    db.execute(
        """
        INSERT INTO sales (product_id, quantity, unit_sale_price, unit_cost_price, channel, sale_date, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            order["product_id"],
            order["quantity"],
            product["sale_price"],
            product["cost_price"],
            order["channel"],
            datetime.now().isoformat(timespec="seconds"),
            f"Venta convertida desde pedido #{order_id}",
        ),
    )
    db.execute("UPDATE products SET stock = stock - ? WHERE id = ?", (order["quantity"], order["product_id"]))
    db.execute("UPDATE orders SET status = 'completado' WHERE id = ?", (order_id,))
    db.commit()
    return redirect(url_for("dashboard"))


@app.route("/strategy")
def strategy():
    return render_template("strategy.html")


if __name__ == "__main__":
    init_db()
    app.run(debug=True, host="0.0.0.0", port=5000)
