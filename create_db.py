import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

# Drop existing table (optional: only if you want fresh data)
cursor.execute("DROP TABLE IF EXISTS sales_data")

# Create table
cursor.execute("""
CREATE TABLE sales_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    sales INTEGER
)
""")

# Generate 1 year of daily sales
start_date = datetime.now() - timedelta(days=365)
for i in range(365):
    date = (start_date + timedelta(days=i)).strftime("%Y-%m-%d")
    sales = random.randint(50, 200)  # random sales per day
    cursor.execute("INSERT INTO sales_data (date, sales) VALUES (?, ?)", (date, sales))

conn.commit()
conn.close()

print("Database filled with random sales data.")
