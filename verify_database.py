
from src.database import get_connection

connection = get_connection()

print("Database connected successfully!")

result = connection.execute(
    "PRAGMA foreign_keys"
).fetchone()

print("Foreign keys enabled:", result[0])

connection.close()
