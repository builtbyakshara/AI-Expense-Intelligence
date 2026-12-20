from fastapi.testclient import TestClient
from unittest.mock import patch
import pytest
from main import app
from ollama_test import ExtractedExpense
client=TestClient(app)
def test_health():
    response = client.get("/health")
    result = response.json()
    assert response.status_code == 200
    assert result == {"status": "ok"}

def test_invalid_expense():
    response= client.post("/expenses", json={
        "item":"pizza",
        "amount":-25,
        "category":"food"
    })
    assert response.status_code==422    

def test_valid_expense():
    with patch("main.add_expense",return_value=101):
        response= client.post("/expenses", json={
        "item":"pizza",
        "amount":25,
        "category":"food"
        })
        result=response.json()
        assert result=={"id":101,
                "item":"pizza",
                "amount":25,
                "category":"food"}

        assert response.status_code==201

def test_missing_expense():
    with patch("main.get_expense_by_id", return_value=None):
        response= client.get("/expenses/999")
        result=response.json()
        assert response.status_code==404 
        assert result=={"detail":"Expense not found"}


def test_ai_extraction_success():
    extracted = ExtractedExpense(
        item="pizza",
        amount=25,
        category="food"
    )

    with patch("main.extract_expense", return_value=extracted):
        response = client.post(
            "/expenses/extract",
            json={"sentence": "I spent $25 on pizza"}
        )

    assert response.status_code == 200
    assert response.json() == {
        "item": "pizza",
        "amount": 25,
        "category": "food"
    }


def test_ai_extraction_failure():
    with patch("main.extract_expense", return_value=None):
        response = client.post(
            "/expenses/extract",
            json={"sentence": "I bought something"}
        )

    assert response.status_code == 422

def test_empty_sentence():
    response = client.post(
        "/expenses/extract",
        json={"sentence": ""}
    )

    assert response.status_code == 422

