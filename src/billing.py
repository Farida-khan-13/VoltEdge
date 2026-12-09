
from src.database import get_connection


class Billing:

    def add_bill(self, meter_id, tariff_id, billing_month,
                 units_consumed, total_amount):
        connection = get_connection()

        try:
            connection.execute("""
                INSERT INTO bills
                (meter_id, tariff_id, billing_month,
                 units_consumed, total_amount)
                VALUES (?, ?, ?, ?, ?)
            """, (meter_id, tariff_id, billing_month,
                  units_consumed, total_amount))

            connection.commit()
            print("Bill generated successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()

    def view_bills(self):
        connection = get_connection()

        try:
            bills = connection.execute(
                "SELECT * FROM bills"
            ).fetchall()

            for bill in bills:
                print(bill)

        finally:
            connection.close()

    def update_bill(self, bill_id, tariff_id, billing_month,
                    units_consumed, total_amount, bill_status):
        connection = get_connection()

        try:
            connection.execute("""
                UPDATE bills
                SET tariff_id = ?, billing_month = ?,
                    units_consumed = ?, total_amount = ?,
                    bill_status = ?
                WHERE bill_id = ?
            """, (
                tariff_id, billing_month, units_consumed,
                total_amount, bill_status, bill_id
            ))

            connection.commit()
            print("Bill updated successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()

    def delete_bill(self, bill_id):
        connection = get_connection()

        try:
            connection.execute(
                "DELETE FROM bills WHERE bill_id = ?",
                (bill_id,)
            )

            connection.commit()
            print("Bill deleted successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()
