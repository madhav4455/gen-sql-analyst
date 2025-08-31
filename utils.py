import sqlite3

# Function to connect to the SQLite database
def connect_db(db_name="sales_data.db"):
    return sqlite3.connect(db_name)

# Function to create the database schema
def create_schema():
    conn = connect_db()
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sales DECIMAL(10, 2),
        date DATE
    );
    """)
    
    conn.commit()
    conn.close()

# Function to insert sample data
def insert_sample_data():
    conn = connect_db()
    cursor = conn.cursor()
    
    sample_data = [
        (200.5, "2025-05-01"),
        (300.8, "2025-06-01"),
        (150.3, "2025-07-01"),
        # Add more sample data if needed
    ]
    
    cursor.executemany("INSERT INTO sales_data (sales, date) VALUES (?, ?)", sample_data)
    
    conn.commit()
    conn.close()
