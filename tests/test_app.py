"""Tests for the clean base Expense Tracker API."""

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from expense_api.app import app
from expense_api.database import init_db


@pytest.fixture(autouse=True)
def temp_db(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    db_file = tmp_path / "test_expenses.db"
    monkeypatch.setenv("EXPENSE_DB_PATH", str(db_file))
    init_db()


def test_health():
    with TestClient(app) as client:
        resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_and_list_expenses():
    with TestClient(app) as client:
        created = client.post(
            "/expenses",
            json={"title": "Train ticket", "category": "travel", "amount": 42.5},
        )
        assert created.status_code == 201
        data = created.json()
        assert data["title"] == "Train ticket"

        listed = client.get("/expenses", params={"category": "travel"})
        assert listed.status_code == 200
        assert len(listed.json()) == 1


def test_summary():
    with TestClient(app) as client:
        client.post("/expenses", json={"title": "Coffee", "category": "food", "amount": 3.5})
        client.post("/expenses", json={"title": "Lunch", "category": "food", "amount": 14.5})
        summary = client.get("/expenses/summary")
    assert summary.status_code == 200
    assert summary.json() == {
        "total_count": 2,
        "total_amount": 18.0,
        "by_category": {"food": 18.0},
    }
