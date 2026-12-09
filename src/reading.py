
from src.database import get_connection


class Reading:

    def add_reading(self, meter_id, reading_date,
                    reading_value, units_consumed):
        connection = get_connection()

        try:
            connection.execute("""
                INSERT INTO readings
                (meter_id, reading_date, reading_value, units_consumed)
                VALUES (?, ?, ?, ?)
            """, (meter_id, reading_date, reading_value, units_consumed))

            connection.commit()
            print("Reading added successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()

    def view_readings(self):
        connection = get_connection()

        try:
            readings = connection.execute(
                "SELECT * FROM readings"
            ).fetchall()

            for reading in readings:
                print(reading)

        finally:
            connection.close()

    def update_reading(self, reading_id, reading_date,
                       reading_value, units_consumed):
        connection = get_connection()

        try:
            connection.execute("""
                UPDATE readings
                SET reading_date = ?, reading_value = ?,
                    units_consumed = ?
                WHERE reading_id = ?
            """, (
                reading_date, reading_value,
                units_consumed, reading_id
            ))

            connection.commit()
            print("Reading updated successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()

    def delete_reading(self, reading_id):
        connection = get_connection()

        try:
            connection.execute(
                "DELETE FROM readings WHERE reading_id = ?",
                (reading_id,)
            )

            connection.commit()
            print("Reading deleted successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()
