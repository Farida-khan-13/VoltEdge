
from src.database import get_connection


class Meter:

    def add_meter(self, meter_number, customer_id, tariff_id,
                  installation_date):
        connection = get_connection()

        try:
            connection.execute("""
                INSERT INTO meters
                (meter_number, customer_id, tariff_id, installation_date)
                VALUES (?, ?, ?, ?)
            """, (meter_number, customer_id, tariff_id, installation_date))

            connection.commit()
            print("Meter added successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()

    def view_meters(self):
        connection = get_connection()

        try:
            meters = connection.execute(
                "SELECT * FROM meters"
            ).fetchall()

            for meter in meters:
                print(meter)

        finally:
            connection.close()

    def update_meter(self, meter_id, meter_number, tariff_id,
                     installation_date, meter_status):
        connection = get_connection()

        try:
            connection.execute("""
                UPDATE meters
                SET meter_number = ?, tariff_id = ?,
                    installation_date = ?, meter_status = ?
                WHERE meter_id = ?
            """, (
                meter_number, tariff_id, installation_date,
                meter_status, meter_id
            ))

            connection.commit()
            print("Meter updated successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()

    def delete_meter(self, meter_id):
        connection = get_connection()

        try:
            connection.execute(
                "DELETE FROM meters WHERE meter_id = ?",
                (meter_id,)
            )

            connection.commit()
            print("Meter deleted successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()
