import sqlite3

conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

cursor.execute("""
SELECT strftime('%Y-%m', date) AS month, SUM(sales) AS total_sales
FROM sales_data
WHERE date >= date('now', '-6 months')
GROUP BY month
ORDER BY month;
""")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
