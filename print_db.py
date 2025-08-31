import sqlite3

conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

cursor.execute("SELECT date, sales FROM sales_data ORDER BY date LIMIT 20;")  # first 20 rows
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()

#python print_db.py
