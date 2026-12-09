
import sqlite3
import pandas as pd

# Connect to the database
connection = sqlite3.connect("data/voltedge.db")

# Load readings into a Pandas DataFrame
df = pd.read_sql_query(
    "SELECT * FROM readings",
    connection
)

connection.close()

print("Original records:", len(df))

# Create sample data errors for cleaning practice
# These changes are only in Pandas, not in the database.

# Add one duplicate reading
df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

# Create one decreasing meter reading
df.loc[
    (df["meter_id"] == 2) &
    (df["reading_date"].str.startswith("2025-02")),
    "reading_value"
] = 1

# Remove one month to simulate a missing reading
df = df[
    ~(
        (df["meter_id"] == 1) &
        (df["reading_date"].str.startswith("2025-06"))
    )
]

# 1. Remove duplicate readings
df = df.drop_duplicates(
    subset=["meter_id", "reading_date"]
)

# 2. Sort readings by meter and date
df = df.sort_values(
    ["meter_id", "reading_date"]
)

# 3. Find decreasing meter readings
df["previous_reading"] = (
    df.groupby("meter_id")["reading_value"].shift(1)
)

invalid = df["reading_value"] < df["previous_reading"]

print("Decreasing readings found:", invalid.sum())

# Remove decreasing readings
df = df[~invalid].copy()

# 4. Create billing month column
df["billing_month"] = pd.to_datetime(
    df["reading_date"]
).dt.to_period("M").astype(str)

# 5. Find missing billing months
expected_months = pd.period_range(
    "2025-01", "2025-12", freq="M"
).astype(str)

missing_count = 0

for meter_id in df["meter_id"].unique():

    actual_months = df[
        df["meter_id"] == meter_id
    ]["billing_month"].tolist()

    missing = set(expected_months) - set(actual_months)

    missing_count += len(missing)

print("Missing billing months found:", missing_count)

print("Records after cleaning:", len(df))

print("\nCleaned data:")
print(df.head())

# Save cleaned data
df.to_csv("data/cleaned_readings.csv", index=False)

print("\nCleaned data saved successfully!")
