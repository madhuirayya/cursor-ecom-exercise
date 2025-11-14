import os
import sqlite3
import pandas as pd

DATA_DIR = "data"
DB_FILE = "ecom.db"

def read_csv(name):
    path = os.path.join(DATA_DIR, name)
    print(f"Reading {path}")
    return pd.read_csv(path)

def create_tables(conn):
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON;")
    cur.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        email TEXT,
        name TEXT,
        created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        sku TEXT,
        name TEXT,
        category TEXT,
        price REAL
    );
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        user_id INTEGER,
        order_date TEXT,
        status TEXT,
        total_amount REAL,
        FOREIGN KEY(user_id) REFERENCES users(user_id)
    );
    CREATE TABLE IF NOT EXISTS order_items (
        order_item_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        product_id INTEGER,
        quantity INTEGER,
        unit_price REAL,
        FOREIGN KEY(order_id) REFERENCES orders(order_id),
        FOREIGN KEY(product_id) REFERENCES products(product_id)
    );
    CREATE TABLE IF NOT EXISTS payments (
        payment_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        payment_date TEXT,
        amount REAL,
        payment_method TEXT,
        payment_status TEXT,
        FOREIGN KEY(order_id) REFERENCES orders(order_id)
    );
    """)
    conn.commit()
    print("Tables created/verified.")

def insert_dataframe(conn, df, table_name):
    df.to_sql(table_name, conn, if_exists='append', index=False)
    print(f"Inserted {len(df)} rows into {table_name}")

def main():
    if os.path.exists(DB_FILE):
        print(f"Removing existing {DB_FILE}")
        os.remove(DB_FILE)

    conn = sqlite3.connect(DB_FILE)
    conn.execute("PRAGMA foreign_keys = ON;")

    create_tables(conn)

    insert_dataframe(conn, read_csv("users.csv"), "users")
    insert_dataframe(conn, read_csv("products.csv"), "products")
    insert_dataframe(conn, read_csv("orders.csv"), "orders")
    insert_dataframe(conn, read_csv("order_items.csv"), "order_items")
    insert_dataframe(conn, read_csv("payments.csv"), "payments")

    cur = conn.cursor()
    for t in ["users","products","orders","order_items","payments"]:
        cur.execute(f"SELECT COUNT(*) FROM {t}")
        print(f"{t}: {cur.fetchone()[0]} rows")

    conn.commit()
    conn.close()
    print("✔ Database created:", DB_FILE)

if __name__ == "__main__":
    main()
