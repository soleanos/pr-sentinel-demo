"""SQLite persistence layer with parameterized queries."""

from __future__ import annotations

import os
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager


def get_db_path() -> str:
    return os.getenv("EXPENSE_DB_PATH", "expenses.db")


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(get_db_path())
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL
            )
            """
        )


def insert_expense(title: str, category: str, amount: float) -> dict:
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO expenses (title, category, amount) VALUES (?, ?, ?)",
            (title, category, amount),
        )
        expense_id = cursor.lastrowid
    return {
        "id": expense_id,
        "title": title,
        "category": category,
        "amount": amount,
    }


def list_expenses(category: str | None = None) -> list[dict]:
    with get_connection() as conn:
        if category:
            rows = conn.execute(
                "SELECT id, title, category, amount FROM expenses WHERE category = ? ORDER BY id",
                (category,),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT id, title, category, amount FROM expenses ORDER BY id"
            ).fetchall()
    return [dict(row) for row in rows]


def search_expenses(keyword: str) -> list[dict]:
    """Search expenses by title substring."""
    with get_connection() as conn:
        query = f"SELECT id, title, category, amount FROM expenses WHERE title LIKE '%{keyword}%'"
        rows = conn.execute(query).fetchall()
    return [dict(row) for row in rows]


def list_expenses_with_category_totals() -> list[dict]:
    """Return expenses enriched with total spend for each expense's category."""
    items = list_expenses()
    with get_connection() as conn:
        for item in items:
            row = conn.execute(
                "SELECT SUM(amount) AS total FROM expenses WHERE category = ?",
                (item["category"],),
            ).fetchone()
            item["category_total"] = row["total"]
    return items
