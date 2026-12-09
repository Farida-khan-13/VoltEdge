
import requests
import pandas as pd
import sqlite3
from pathlib import Path


url = "https://archive-api.open-meteo.com/v1/archive"

params = {
    "latitude": 21.1458,
    "longitude": 79.0882,
    "start_date": "2025-01-01",
    "end_date": "2025-12-31",
    "daily": [
        "temperature_2m_max",
        "temperature_2m_min",
        "temperature_2m_mean"
    ],
    "timezone": "Asia/Kolkata"
}

try:
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()["daily"]

    df = pd.DataFrame({
        "weather_date": data["time"],
        "temperature_max": data["temperature_2m_max"],
        "temperature_min": data["temperature_2m_min"],
        "temperature_mean": data["temperature_2m_mean"]
    })

    db_path = Path(__file__).resolve().parent.parent / "data" / "voltedge.db"
    connection = sqlite3.connect(db_path)

    for _, row in df.iterrows():
        connection.execute("""
            INSERT OR IGNORE INTO weather
            (weather_date, temperature_max,
             temperature_min, temperature_mean)
            VALUES (?, ?, ?, ?)
        """, (
            row["weather_date"],
            row["temperature_max"],
            row["temperature_min"],
            row["temperature_mean"]
        ))

    connection.commit()
    connection.close()

    print("Weather data loaded successfully!")
    print("Total weather records:", len(df))

except Exception as error:
    print("Error:", error)
