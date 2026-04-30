"""Solutions for the Database Integration assignment."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Iterable, Sequence


DEFAULT_DB_PATH = Path(__file__).with_name("retail.db")


def get_connection(db_path: str | Path | None = None) -> sqlite3.Connection:
    path = Path(db_path) if db_path is not None else DEFAULT_DB_PATH
    connection = sqlite3.connect(path)
    return connection


def create_customers_table(conn: sqlite3.Connection) -> str:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return "Customers table created successfully."


def create_orders_table(conn: sqlite3.Connection) -> str:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            FOREIGN KEY(customer_id) REFERENCES customers(id)
        )
        """
    )
    conn.commit()
    return "Orders table created successfully."


def add_customer_data(
    conn: sqlite3.Connection,
    customers: Sequence[tuple[str, str]] | None = None,
) -> str:
    customers = customers or [
        ("Alex", "alex@mail.com"),
        ("John", "john@mail.com"),
        ("Riya", "riya@mail.com"),
    ]
    conn.executemany("INSERT INTO customers (name, email) VALUES (?, ?)", customers)
    conn.commit()
    return f"{len(customers)} customer records added successfully."


def get_all_customers(conn: sqlite3.Connection) -> list[str]:
    rows = conn.execute("SELECT name, email FROM customers ORDER BY id").fetchall()
    return [f"{name} - {email}" for name, email in rows]


def update_customer_email(conn: sqlite3.Connection, customer_id: int, email: str) -> str:
    conn.execute("UPDATE customers SET email = ? WHERE id = ?", (email, customer_id))
    conn.commit()
    return "Email updated successfully."


def delete_specific_customer(conn: sqlite3.Connection, name: str) -> str:
    conn.execute("DELETE FROM customers WHERE name = ?", (name,))
    conn.commit()
    return "Customer deleted successfully."


def filter_customers_by_domain(conn: sqlite3.Connection, suffix: str = "mail.com") -> list[str]:
    rows = conn.execute(
        "SELECT name, email FROM customers WHERE email LIKE ? ORDER BY id",
        (f"%{suffix}",),
    ).fetchall()
    return [f"{name} - {email}" for name, email in rows]


def seed_orders(
    conn: sqlite3.Connection,
    orders: Sequence[tuple[int, int]] | None = None,
) -> str:
    orders = orders or [(1001, 1), (1002, 2), (1003, 1), (1004, 1), (1005, 3)]
    conn.executemany("INSERT INTO orders (order_id, customer_id) VALUES (?, ?)", orders)
    conn.commit()
    return f"{len(orders)} order records added successfully."


def join_customers_orders(conn: sqlite3.Connection) -> list[str]:
    rows = conn.execute(
        """
        SELECT c.name, o.order_id
        FROM customers AS c
        INNER JOIN orders AS o ON c.id = o.customer_id
        ORDER BY o.order_id
        """
    ).fetchall()
    return [f"{name} - OrderID: {order_id}" for name, order_id in rows]


def complex_transaction(conn: sqlite3.Connection) -> str:
    try:
        conn.execute("BEGIN")
        conn.execute("INSERT INTO customers (name, email) VALUES (?, ?)", ("Temp", "temp@mail.com"))
        conn.execute("DELETE FROM customers WHERE name = ?", ("Missing",))
        raise RuntimeError("Simulated failure")
    except Exception:
        conn.rollback()
        return "Transaction rolled back due to error."


def top_customers_report(conn: sqlite3.Connection, limit: int = 3) -> list[str]:
    rows = conn.execute(
        """
        SELECT c.name, COUNT(o.order_id) AS order_count
        FROM customers AS c
        JOIN orders AS o ON c.id = o.customer_id
        GROUP BY c.id, c.name
        ORDER BY order_count DESC, c.name ASC
        LIMIT ?
        """,
        (limit,),
    ).fetchall()
    lines = [f"Top {limit} Customers:"]
    for index, (name, order_count) in enumerate(rows, start=1):
        lines.append(f"{index}. {name} - {order_count} Orders")
    return lines


def bootstrap_demo_database(db_path: str | Path | None = None) -> sqlite3.Connection:
    conn = get_connection(db_path)
    create_customers_table(conn)
    create_orders_table(conn)
    conn.execute("DELETE FROM orders")
    conn.execute("DELETE FROM customers")
    add_customer_data(conn)
    seed_orders(conn)
    return conn


if __name__ == "__main__":
    conn = bootstrap_demo_database()
    print(create_customers_table(conn))
    print(add_customer_data(conn))
    print(get_all_customers(conn))
