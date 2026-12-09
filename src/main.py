
from src.customer import Customer
from src.meter import Meter
from src.reading import Reading
from src.billing import Billing
from src.tariff import Tariff
from src.analytics import Analytics


customer = Customer()
meter = Meter()
reading = Reading()
billing = Billing()
tariff = Tariff()
analytics = Analytics()


while True:

    print("\n===== VOLTEDGE SYSTEM =====")
    print("1. Add Customer")
    print("2. View Customers")
    print("3. Update Customer")
    print("4. Delete Customer")
    print("5. Add Meter")
    print("6. View Meters")
    print("7. Update Meter")
    print("8. Delete Meter")
    print("9. Add Reading")
    print("10. View Readings")
    print("11. Update Reading")
    print("12. Delete Reading")
    print("13. Generate Bill")
    print("14. View Bills")
    print("15. Update Bill")
    print("16. Delete Bill")
    print("17. Total Consumption")
    print("18. Highest Consumption")
    print("19. Exit")

    choice = input("\nEnter your choice: ")

    try:

        if choice == "1":
            name = input("Customer name: ")
            address = input("Address: ")
            phone = input("Phone: ")
            email = input("Email: ")
            customer.add_customer(name, address, phone, email)

        elif choice == "2":
            customer.view_customers()

        elif choice == "3":
            customer_id = int(input("Customer ID: "))
            name = input("New name: ")
            address = input("New address: ")
            phone = input("New phone: ")
            email = input("New email: ")
            customer.update_customer(
                customer_id, name, address, phone, email
            )

        elif choice == "4":
            customer_id = int(input("Customer ID to delete: "))
            customer.delete_customer(customer_id)

        elif choice == "5":
            number = input("Meter number: ")
            customer_id = int(input("Customer ID: "))
            tariff_id = int(input("Tariff ID: "))
            install_date = input("Installation date: ")
            meter.add_meter(
                number, customer_id, tariff_id, install_date
            )

        elif choice == "6":
            meter.view_meters()

        elif choice == "7":
            meter_id = int(input("Meter ID: "))
            number = input("New meter number: ")
            tariff_id = int(input("New tariff ID: "))
            install_date = input("New installation date: ")
            status = input("Meter status (Active/Inactive): ")
            meter.update_meter(
                meter_id, number, tariff_id, install_date, status
            )

        elif choice == "8":
            meter_id = int(input("Meter ID to delete: "))
            meter.delete_meter(meter_id)

        elif choice == "9":
            meter_id = int(input("Meter ID: "))
            date = input("Reading date: ")
            value = float(input("Meter reading value: "))
            units = float(input("Units consumed: "))
            reading.add_reading(meter_id, date, value, units)

        elif choice == "10":
            reading.view_readings()

        elif choice == "11":
            reading_id = int(input("Reading ID: "))
            date = input("New reading date: ")
            value = float(input("New meter reading value: "))
            units = float(input("New units consumed: "))
            reading.update_reading(
                reading_id, date, value, units
            )

        elif choice == "12":
            reading_id = int(input("Reading ID to delete: "))
            reading.delete_reading(reading_id)

        elif choice == "13":
            meter_id = int(input("Meter ID: "))
            tariff_id = int(input("Tariff ID: "))
            month = input("Billing month (YYYY-MM): ")
            units = float(input("Units consumed: "))

            amount = tariff.calculate_bill(units, tariff_id)

            if amount is not None:
                billing.add_bill(
                    meter_id, tariff_id, month, units, amount
                )
                print("Bill amount: Rs.", round(amount, 2))

        elif choice == "14":
            billing.view_bills()

        elif choice == "15":
            bill_id = int(input("Bill ID: "))
            tariff_id = int(input("New tariff ID: "))
            month = input("New billing month: ")
            units = float(input("New units consumed: "))
            status = input("Bill status (Paid/Unpaid): ")

            amount = tariff.calculate_bill(units, tariff_id)

            if amount is not None:
                billing.update_bill(
                    bill_id, tariff_id, month,
                    units, amount, status
                )

        elif choice == "16":
            bill_id = int(input("Bill ID to delete: "))
            billing.delete_bill(bill_id)

        elif choice == "17":
            analytics.total_consumption()

        elif choice == "18":
            analytics.highest_consumption()

        elif choice == "19":
            print("Thank you for using VoltEdge!")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError:
        print("Please enter a valid number.")
