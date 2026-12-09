
import sqlite3

connection = sqlite3.connect("data/voltedge.db")

tables = [
    "customers",
    "meters",
    "tariffs",
    "readings",
    "bills",
    "weather"
]

for table in tables:
    count = connection.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count} records")

connection.close()
