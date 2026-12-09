
-- ==========================================
-- VoltEdge Smart Meter Billing System
-- Database Schema
-- ==========================================

PRAGMA foreign_keys = ON;

-- 1. CUSTOMERS TABLE
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    address TEXT NOT NULL,
    phone TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE
);

-- 2. TARIFFS TABLE
CREATE TABLE IF NOT EXISTS tariffs (
    tariff_id INTEGER PRIMARY KEY AUTOINCREMENT,
    tariff_name TEXT NOT NULL UNIQUE,
    rate_first_100 REAL NOT NULL CHECK(rate_first_100 >= 0),
    rate_next_100 REAL NOT NULL CHECK(rate_next_100 >= 0),
    rate_above_200 REAL NOT NULL CHECK(rate_above_200 >= 0)
);

-- 3. METERS TABLE
CREATE TABLE IF NOT EXISTS meters (
    meter_id INTEGER PRIMARY KEY AUTOINCREMENT,
    meter_number TEXT NOT NULL UNIQUE,
    customer_id INTEGER NOT NULL,
    tariff_id INTEGER NOT NULL,
    installation_date TEXT NOT NULL,
    meter_status TEXT DEFAULT 'Active'
        CHECK(meter_status IN ('Active', 'Inactive')),

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    FOREIGN KEY (tariff_id)
        REFERENCES tariffs(tariff_id)
);

-- 4. READINGS TABLE
CREATE TABLE IF NOT EXISTS readings (
    reading_id INTEGER PRIMARY KEY AUTOINCREMENT,
    meter_id INTEGER NOT NULL,
    reading_date TEXT NOT NULL,
    reading_value REAL NOT NULL CHECK(reading_value >= 0),
    units_consumed REAL NOT NULL CHECK(units_consumed >= 0),

    UNIQUE(meter_id, reading_date),

    FOREIGN KEY (meter_id)
        REFERENCES meters(meter_id)
);

-- 5. BILLS TABLE
CREATE TABLE IF NOT EXISTS bills (
    bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
    meter_id INTEGER NOT NULL,
    tariff_id INTEGER NOT NULL,
    billing_month TEXT NOT NULL,
    units_consumed REAL NOT NULL CHECK(units_consumed >= 0),
    total_amount REAL NOT NULL CHECK(total_amount >= 0),
    bill_status TEXT DEFAULT 'Unpaid'
        CHECK(bill_status IN ('Paid', 'Unpaid')),

    UNIQUE(meter_id, billing_month),

    FOREIGN KEY (meter_id)
        REFERENCES meters(meter_id),

    FOREIGN KEY (tariff_id)
        REFERENCES tariffs(tariff_id)
);

-- 6. WEATHER TABLE
CREATE TABLE IF NOT EXISTS weather (
    weather_id INTEGER PRIMARY KEY AUTOINCREMENT,
    weather_date TEXT NOT NULL UNIQUE,
    temperature_max REAL,
    temperature_min REAL,
    temperature_mean REAL
);
