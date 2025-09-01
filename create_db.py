import sqlite3

conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

# Drop old table (if exists)
cursor.execute("DROP TABLE IF EXISTS sales_data")

# Create table with product column
cursor.execute("""
CREATE TABLE sales_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    product TEXT,
    sales INTEGER
)
""")

# Insert sample data
cursor.executemany("""
INSERT INTO sales_data (date, product, sales)
VALUES (?, ?, ?)
""", [
    ("2025-01-01", "Laptop", 150),
    ("2025-02-01", "Laptop", 200),
    ("2025-03-01", "Laptop", 180),
    ("2025-01-01", "Phone", 250),
    ("2025-02-01", "Phone", 300),
    ("2025-03-01", "Phone", 280),
])

conn.commit()
conn.close()
print("Database created with product column ✅")


#create_db.py