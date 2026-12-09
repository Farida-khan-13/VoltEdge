# VoltEdge – Smart Meter Billing and Consumption Analytics System

## 1. Project Description

VoltEdge is a Python-based electricity billing and consumption analysis system for an electricity distribution company in Nagpur.

The system manages customers, meters, electricity readings, tariffs and bills using an SQLite database.

It also uses Pandas for data cleaning and analysis and the Open-Meteo API for weather data.

## 2. Technologies Used

- Python
- SQLite
- Pandas
- Requests
- Pytest
- Open-Meteo API

## 3. Project Features

- Customer management
- Meter management
- Electricity reading management
- Bill generation using slab-wise tariffs
- Total electricity consumption analysis
- Top 5 meters by consumption
- Data cleaning using Pandas
- Customer consumption analysis
- Weather data collection
- Automated testing using Pytest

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
│   └── weather.py
│
├── tests/
│   └── test_voltedge.py
│
├── schema.sql
├── seed.py
├── create_database.py
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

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

## 6. Running the Project

Create the database:

```bash
python create_database.py
```

Insert sample data:

```bash
python seed.py
```

Run the application:

```bash
python -m src.main
```

## 7. Running Data Processing

Clean electricity readings:

```bash
python -m pipeline.cleaning
```

Analyse customer consumption:

```bash
python -m pipeline.analysis
```

Fetch and load weather data:

```bash
python -m pipeline.weather
```

## 8. Running Tests

Run the test suite:

```bash
python -m pytest tests/ -v
```

## 9. Database

The project uses SQLite with the following main tables:

- Customers
- Meters
- Readings
- Bills
- Tariffs
- Weather

Foreign keys and database constraints help maintain data integrity.

## 10. Conclusion

VoltEdge demonstrates how Python, SQL and Pandas can be used together to manage electricity billing, clean data and analyse customer consumption.

The system also collects weather information to support further consumption analysis.