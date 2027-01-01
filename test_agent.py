import pytest

import agent
import database
from reader import EmailInfo


@pytest.fixture(autouse=True)
def empty_logbook(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_FILE", str(tmp_path / "test.db"))
    database.create_database()


def pretend_ai_reads(monkeypatch, request_type, order_id):
    answer = EmailInfo(request_type=request_type, order_id=order_id, reason="test")
    monkeypatch.setattr(agent, "read_email", lambda email: answer)


def pretend_order(monkeypatch, days):
    order = {"order_id": 1, "customer": "Test", "product": "Cup", "price": 10.0, "days_since_delivery": days}
    monkeypatch.setattr(agent, "find_order", lambda order_id: order)


def test_day_14_needs_approval(monkeypatch):
    pretend_ai_reads(monkeypatch, "refund", 1)
    pretend_order(monkeypatch, days=14)
    message, order = agent.review_email("Refund order 1")
    assert order is not None


def test_day_15_is_refused(monkeypatch):
    pretend_ai_reads(monkeypatch, "refund", 1)
    pretend_order(monkeypatch, days=15)
    message, order = agent.review_email("Refund order 1")
    assert order is None
    assert "14 days" in message


def test_second_refund_is_refused(monkeypatch):
    pretend_ai_reads(monkeypatch, "refund", 1)
    pretend_order(monkeypatch, days=3)
    database.save_decision(1, "approved", "Money sent back.")
    message, order = agent.review_email("Refund order 1")
    assert order is None
    assert "already refunded" in message


def test_invented_order_number_is_caught(monkeypatch):
    pretend_ai_reads(monkeypatch, "refund", 1042)
    message, order = agent.review_email("I want a refund, my cup is broken.")
    assert order is None
    assert "order number" in message


def test_general_question_goes_to_human(monkeypatch):
    pretend_ai_reads(monkeypatch, "other", None)
    message, order = agent.review_email("What are your opening hours?")
    assert order is None
    assert "human" in message