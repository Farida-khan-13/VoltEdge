# VoltEdge – Smart Meter Billing and Consumption Analytics System

## 1. Project Description

VoltEdge is a Python-based Smart Meter Billing and Consumption Analytics System developed for an electricity distribution company in Nagpur.

The system manages customers, meters, electricity readings, tariffs and bills using an SQLite relational database.

It uses Python for database operations, Pandas for data cleaning and analysis, and the Open-Meteo API for weather data collection.

The project uses synthetic data to simulate a large electricity distribution system with 50,000 meters.

## 2. Technologies Used

- Python
- SQLite
- Pandas
- Requests
- Faker
- Open-Meteo API
- Pytest
- Git and GitHub

## 3. Project Features

- Customer, meter, reading and bill management (CRUD operations).
- Slab-wise electricity bill calculation using the Tariff class.
- Total and highest electricity consumption analysis.
- Synthetic data generation for 50,000 meters.
- Data cleaning using Pandas.
- Duplicate and invalid reading detection.
- Customer-wise consumption analysis.
- Monthly weather and electricity consumption comparison.
- SQL analysis using JOIN, GROUP BY, CTE and window functions.
- Consumption change analysis using SQL views.
- Query performance analysis using indexes.
- Error logging and automated testing using Pytest.

## 4. Project Structure

```text
VoltEdge/
│
├── data/
├── src/
│   ├── database.py
│   ├── customer.py
│   ├── meter.py
│   ├── reading.py
│   ├── billing.py
│   ├── tariff.py
│   ├── analytics.py
│   └── main.py
│
├── pipeline/
│   ├── cleaning.py
│   ├── analysis.py
│   ├── weather.py
│   └── etl.py
│
├── tests/
│   └── test_voltedge.py
│
├── logs/
├── schema.sql
├── seed.py
├── create_database.py
├── check_data.py
├── analysis.sql
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

Clone the repository and open the project folder.

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create the data folder:

```bash
mkdir -p data logs
```

## 6. Database Creation and Data Generation

Create the SQLite database:

```bash
python create_database.py
```

Generate synthetic data:

```bash
python seed.py
```

The seed script generates data for 50,000 customers and meters, with 12 months of electricity readings and bills per meter.

## 7. Running the Application

Start the menu-driven CLI application:

```bash
python -m src.main
```

The application supports customer, meter, reading and bill management, along with consumption analytics.

## 8. Data Processing and Analysis

Clean electricity readings:

```bash
python -m pipeline.cleaning
```

Analyse customer consumption and compare it with weather data:

```bash
python -m pipeline.analysis
```

Fetch and load historical weather data:

```bash
python -m pipeline.weather
```

## 9. SQL Analysis

The `analysis.sql` file contains queries demonstrating:

- SQL joins and aggregate functions.
- GROUP BY and CTE.
- RANK and running totals using window functions.
- Views to identify consumption changes greater than 50%.
- Index creation and query performance comparison using EXPLAIN QUERY PLAN.

## 10. Testing

Run automated tests:

```bash
python -m pytest tests/ -v
```

The project uses Pytest to test slab-wise tariff calculations.

## 11. Database Tables

The SQLite database contains six main tables:

- Customers
- Meters
- Readings
- Bills
- Tariffs
- Weather

Primary keys, foreign keys, UNIQUE constraints and CHECK constraints help maintain data integrity.

## 12. Logging and Version Control

The project uses Python logging to record database connection errors.

Git is used for version control, and GitHub is used to maintain the