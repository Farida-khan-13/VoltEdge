
from src.database import get_connection


class Customer:

    def add_customer(self, name, address, phone, email):
        connection = get_connection()

        try:
            connection.execute("""
                INSERT INTO customers
                (customer_name, address, phone, email)
                VALUES (?, ?, ?, ?)
            """, (name, address, phone, email))

            connection.commit()
            print("Customer added successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()

    def view_customers(self):
        connection = get_connection()

        try:
            customers = connection.execute(
                "SELECT * FROM customers"
            ).fetchall()

            for customer in customers:
                print(customer)

        finally:
            connection.close()

    def update_customer(self, customer_id, name, address, phone, email):
        connection = get_connection()

        try:
            connection.execute("""
                UPDATE customers
                SET customer_name = ?, address = ?,
                    phone = ?, email = ?
                WHERE customer_id = ?
            """, (name, address, phone, email, customer_id))

            connection.commit()
            print("Customer updated successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()

    def delete_customer(self, customer_id):
        connection = get_connection()

        try:
            connection.execute(
                "DELETE FROM customers WHERE customer_id = ?",
                (customer_id,)
            )

            connection.commit()
            print("Customer deleted successfully!")

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()
