import sqlite3
import random
import calendar
from datetime import date
from pathlib import Path
from faker import Faker

fake = Faker("en_IN")
random.seed(42)
Faker.seed(42)

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "voltedge.db"


def calculate_bill(units, tariff):
    first = min(units, 100)
    second = min(max(units - 100, 0), 100)
    third = max(units - 200, 0)

    return (
        first * tariff[0]
        + second * tariff[1]
        + third * tariff[2]
    )


def seed_database():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    cursor = connection.cursor()

    try:
        # 1. Insert tariffs
        tariffs = [
            ("Residential", 3, 5, 7),
            ("Commercial", 5, 7, 9),
            ("Industrial", 6, 8, 10)
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO tariffs
            (tariff_name, rate_first_100,
             rate_next_100, rate_above_200)
            VALUES (?, ?, ?, ?)
        """, tariffs)

        # 2. Insert customers
        for i in range(1, 50001):
            phone = f"900000{i:04d}"

            cursor.execute("""
                INSERT OR IGNORE INTO customers
                (customer_name, address, phone, email)
                VALUES (?, ?, ?, ?)
            """, (
                fake.name(),
                fake.address().replace("\n", ", "),
                phone,
                f"customer{i}@voltedge.com"
            ))

        # 3. Insert meters
        for i in range(1, 50001):
            customer_id = cursor.execute(
                "SELECT customer_id FROM customers WHERE phone = ?",
                (f"900000{i:04d}",)
            ).fetchone()[0]

            tariff_id = ((i - 1) % 3) + 1

            cursor.execute("""
                INSERT OR IGNORE INTO meters
                (meter_number, customer_id, tariff_id,
                 installation_date, meter_status)
                VALUES (?, ?, ?, ?, ?)
            """, (
                f"VE-MTR-{i:04d}",
                customer_id,
                tariff_id,
                "2025-01-01",
                "Active"
            ))

        # 4. Generate 12 months of readings and bills
        for i in range(1, 50001):

            meter_id = cursor.execute(
                "SELECT meter_id FROM meters WHERE meter_number = ?",
                (f"VE-MTR-{i:04d}",)
            ).fetchone()[0]

            tariff_id = cursor.execute(
                "SELECT tariff_id FROM meters WHERE meter_id = ?",
                (meter_id,)
            ).fetchone()[0]

            tariff = cursor.execute("""
                SELECT rate_first_100,
                       rate_next_100,
                       rate_above_200
                FROM tariffs
                WHERE tariff_id = ?
            """, (tariff_id,)).fetchone()

            cumulative_reading = 0

            for month in range(1, 13):

                units = random.randint(70, 350)
                cumulative_reading += units

                last_day = calendar.monthrange(2025, month)[1]
                reading_date = date(2025, month, last_day)

                amount = calculate_bill(units, tariff)

                cursor.execute("""
                    INSERT OR IGNORE INTO readings
                    (meter_id, reading_date, reading_value,
                     units_consumed)
                    VALUES (?, ?, ?, ?)
                """, (
                    meter_id,
                    reading_date.isoformat(),
                    cumulative_reading,
                    units
                ))

                cursor.execute("""
                    INSERT OR IGNORE INTO bills
                    (meter_id, tariff_id, billing_month,
                     units_consumed, total_amount, bill_status)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    meter_id,
                    tariff_id,
                    reading_date.strftime("%Y-%m"),
                    units,
                    amount,
                    random.choice(["Paid", "Unpaid"])
                ))

        connection.commit()
        print("Synthetic data generated successfully!")

    except sqlite3.Error as error:
        connection.rollback()
        print("Database error:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    seed_database()