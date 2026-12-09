
from src.database import get_connection


class Analytics:

    def total_consumption(self):
        connection = get_connection()

        try:
            result = connection.execute(
                "SELECT SUM(units_consumed) FROM readings"
            ).fetchone()

            print("Total electricity consumption:", result[0], "units")

        finally:
            connection.close()

    def highest_consumption(self):
        connection = get_connection()

        try:
            result = connection.execute("""
                SELECT meter_id, SUM(units_consumed) AS total
                FROM readings
                GROUP BY meter_id
                ORDER BY total DESC
                LIMIT 5
            """).fetchall()

            print("Top 5 meters by consumption:")

            for row in result:
                print(row)

        finally:
            connection.close()
