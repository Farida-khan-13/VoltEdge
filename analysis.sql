
-- 1. JOIN: Customer, Meter and Reading details

SELECT
    c.customer_id,
    c.customer_name,
    m.meter_number,
    r.reading_date,
    r.units_consumed
FROM customers c
JOIN meters m
    ON c.customer_id = m.customer_id
JOIN readings r
    ON m.meter_id = r.meter_id
LIMIT 10;

-- 2. AGGREGATE FUNCTIONS

-- Total electricity consumption
SELECT SUM(units_consumed) AS total_consumption
FROM readings;

-- Average monthly consumption
SELECT AVG(units_consumed) AS average_consumption
FROM readings;

-- Highest consumption
SELECT MAX(units_consumed) AS highest_consumption
FROM readings;

-- Lowest consumption
SELECT MIN(units_consumed) AS lowest_consumption
FROM readings;

-- Number of readings
SELECT COUNT(*) AS total_readings
FROM readings;

-- 3. GROUP BY: Customer-wise consumption

SELECT
    m.customer_id,
    c.customer_name,
    SUM(r.units_consumed) AS total_consumption
FROM readings r
JOIN meters m
    ON r.meter_id = m.meter_id
JOIN customers c
    ON m.customer_id = c.customer_id
GROUP BY m.customer_id, c.customer_name
ORDER BY total_consumption DESC;


-- 4. CTE: Find customers consuming more than 2500 units

WITH CustomerUsage AS (
    SELECT
        m.customer_id,
        SUM(r.units_consumed) AS total_units
    FROM readings r
    JOIN meters m
        ON r.meter_id = m.meter_id
    GROUP BY m.customer_id
)

SELECT *
FROM CustomerUsage
WHERE total_units > 2500
ORDER BY total_units DESC;

-- 5. WINDOW FUNCTION: Rank customers by consumption

SELECT
    m.customer_id,
    SUM(r.units_consumed) AS total_consumption,
    RANK() OVER (
        ORDER BY SUM(r.units_consumed) DESC
    ) AS customer_rank
FROM readings r
JOIN meters m
    ON r.meter_id = m.meter_id
GROUP BY m.customer_id;


-- 6. WINDOW FUNCTION: Running total of consumption

SELECT
    meter_id,
    reading_date,
    units_consumed,
    SUM(units_consumed) OVER (
        PARTITION BY meter_id
        ORDER BY reading_date
    ) AS running_total
FROM readings
ORDER BY meter_id, reading_date
LIMIT 20;

-- 7. VIEW: Find consumption changes greater than 50%

DROP VIEW IF EXISTS consumption_changes;

CREATE VIEW consumption_changes AS

WITH MonthlyUsage AS (
    SELECT
        meter_id,
        reading_date,
        units_consumed
    FROM readings
),

PreviousUsage AS (
    SELECT
        meter_id,
        reading_date,
        units_consumed,
        LAG(units_consumed) OVER (
            PARTITION BY meter_id
            ORDER BY reading_date
        ) AS previous_units
    FROM MonthlyUsage
)

SELECT
    m.customer_id,
    c.customer_name,
    p.meter_id,
    p.reading_date,
    p.previous_units,
    p.units_consumed,
    ROUND(
        (p.units_consumed - p.previous_units)
        * 100.0 / p.previous_units, 2
    ) AS change_percent
FROM PreviousUsage p
JOIN meters m
    ON p.meter_id = m.meter_id
JOIN customers c
    ON m.customer_id = c.customer_id
WHERE p.previous_units > 0
AND ABS(
    (p.units_consumed - p.previous_units)
    * 100.0 / p.previous_units
) > 50;


-- Display customers with sudden consumption changes

SELECT *
FROM consumption_changes
ORDER BY ABS(change_percent) DESC;


-- 8. QUERY PLAN BEFORE INDEX

EXPLAIN QUERY PLAN
SELECT *
FROM readings
WHERE units_consumed = 350;


-- 9. CREATE INDEX

CREATE INDEX IF NOT EXISTS idx_readings_units
ON readings(units_consumed);


-- 10. QUERY PLAN AFTER INDEX

EXPLAIN QUERY PLAN
SELECT *
FROM readings
WHERE units_consumed = 350;

