
import sqlite3
import pandas as pd

df = pd.read_csv("data/cleaned_readings.csv")

connection = sqlite3.connect("data/voltedge.db")

meters = pd.read_sql_query(
    "SELECT meter_id, customer_id FROM meters", connection
)

customers = pd.read_sql_query(
    "SELECT customer_id, customer_name FROM customers", connection
)

weather = pd.read_sql_query(
    "SELECT weather_date, temperature_mean FROM weather",
    connection
)

connection.close()

# Customer consumption
df = df.merge(meters, on="meter_id")
df = df.merge(customers, on="customer_id")

summary = df.groupby(
    ["customer_id", "customer_name"],
    as_index=False
)["units_consumed"].sum()

summary = summary.sort_values(
    "units_consumed", ascending=False
)

print("\nCustomer Consumption:")
print(summary.head(10))

summary.to_csv("data/customer_consumption.csv", index=False)

# Weather comparison
df["month"] = pd.to_datetime(df["reading_date"]).dt.to_period("M")
weather["month"] = pd.to_datetime(weather["weather_date"]).dt.to_period("M")

usage = df.groupby("month")["units_consumed"].sum()
temperature = weather.groupby("month")["temperature_mean"].mean()

comparison = pd.concat(
    [usage, temperature], axis=1
).dropna()

print("\nWeather vs Electricity Consumption:")
print(comparison)

comparison.to_csv("data/weather_consumption.csv")

print("\nAnalysis completed!")
