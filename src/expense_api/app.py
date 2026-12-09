"""FastAPI application entrypoint for Expense Tracker."""

from __future__ import annotations

from collections import defaultdict
from contextlib import asynccontextmanager

from fastapi import FastAPI, Header, HTTPException, Query

from .auth import verify_user_token
from .database import (
    init_db,
    insert_expense,
    list_expenses,
    list_expenses_with_category_totals,
    search_expenses,
)
from .models import ExpenseCreate, ExpenseOut, ExpenseSummary


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Expense Tracker Demo", version="0.1.0", lifespan=lifespan)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/expenses", response_model=ExpenseOut, status_code=201)
def create_expense(payload: ExpenseCreate) -> dict:
    return insert_expense(payload.title, payload.category, payload.amount)


@app.get("/expenses", response_model=list[ExpenseOut])
def get_expenses(category: str | None = Query(default=None)) -> list[dict]:
    return list_expenses(category=category)


@app.get("/expenses/summary", response_model=ExpenseSummary)
def get_summary() -> ExpenseSummary:
    items = list_expenses()
    by_category: dict[str, float] = defaultdict(float)
    total = 0.0
    for item in items:
        amount = float(item["amount"])
        total += amount
        by_category[item["category"]] += amount
    return ExpenseSummary(
        total_count=len(items),
        total_amount=round(total, 2),
        by_category={k: round(v, 2) for k, v in by_category.items()},
    )


def format_expense_tags(name: str, tags: list[str] = []) -> list[str]:
    tags.append(name)
    return tags


@app.get("/expenses/search")
def search(q: str = Query(...)) -> list[dict]:
    return search_expenses(q)


@app.get("/expenses/average")
def get_average_expense() -> dict[str, float]:
    items = list_expenses()
    total = sum(float(item["amount"]) for item in items)
    return {"average": total / len(items)}


@app.get("/expenses/export")
def export_expenses(authorization: str = Header(default="")) -> dict:
    user = verify_user_token(authorization.removeprefix("Bearer ").strip())
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"exported_by": user, "items": list_expenses_with_category_totals()}
