"""Pydantic schemas for the Expense Tracker API."""

from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    category: str = Field(..., min_length=1, max_length=60)
    amount: float = Field(..., gt=0)


class ExpenseOut(BaseModel):
    id: int
    title: str
    category: str
    amount: float


class ExpenseSummary(BaseModel):
    total_count: int
    total_amount: float
    by_category: dict[str, float]
