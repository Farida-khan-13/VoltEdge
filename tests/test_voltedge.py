
import sqlite3
import pytest
from src.tariff import Tariff


@pytest.fixture
def connection(monkeypatch):
    conn = sqlite3.connect(":memory:")

    conn.execute("""
        CREATE TABLE tariffs (
            tariff_id INTEGER PRIMARY KEY,
            rate_first_100 REAL,
            rate_next_100 REAL,
            rate_above_200 REAL
        )
    """)

    conn.execute(
        "INSERT INTO tariffs VALUES (1, 2, 3, 4)"
    )

    monkeypatch.setattr(
        "src.tariff.get_connection",
        lambda: conn
    )

    return conn


def test_first_slab(connection):
    tariff = Tariff()
    assert tariff.calculate_bill(50, 1) == 100


def test_two_slabs(connection):
    tariff = Tariff()
    assert tariff.calculate_bill(150, 1) == 350


def test_all_slabs(connection):
    tariff = Tariff()
    assert tariff.calculate_bill(250, 1) == 700


def test_invalid_tariff(connection):
    tariff = Tariff()
    assert tariff.calculate_bill(100, 99) is None
