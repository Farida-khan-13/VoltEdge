
from src.database import get_connection


class Tariff:

    def calculate_bill(self, units, tariff_id):
        connection = get_connection()

        try:
            tariff = connection.execute("""
                SELECT rate_first_100, rate_next_100,
                       rate_above_200
                FROM tariffs
                WHERE tariff_id = ?
            """, (tariff_id,)).fetchone()

        finally:
            connection.close()

        if tariff is None:
            print("Tariff not found!")
            return None

        first = min(units, 100)
        second = min(max(units - 100, 0), 100)
        third = max(units - 200, 0)

        return (
            first * tariff[0]
            + second * tariff[1]
            + third * tariff[2]
        )
