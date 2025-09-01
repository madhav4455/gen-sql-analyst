from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Function to execute SQL queries
def execute_query(query, params=()):
    conn = sqlite3.connect("db.sqlite3")
    cursor = conn.cursor()
    cursor.execute(query, params)
    data = cursor.fetchall()
    conn.close()
    return data

# Function to generate insights based on sales data
def generate_insights(rows):
    insights = []
    if not rows:
        return ["No sales data available."]

    # Overall trend
    total_change = rows[-1][1] - rows[0][1]
    if total_change > 0:
        insights.append(f"Overall sales increased by {round((total_change / rows[0][1]) * 100, 2)}% over the selected period.")
    elif total_change < 0:
        insights.append(f"Overall sales decreased by {abs(round((total_change / rows[0][1]) * 100, 2))}% over the selected period.")
    else:
        insights.append("Overall sales remained stable during the selected period.")

    # Month-to-month changes
    for i in range(1, len(rows)):
        diff = rows[i][1] - rows[i-1][1]
        percent = round((diff / rows[i-1][1]) * 100, 2)
        if diff > 0:
            insights.append(f"Sales rose by {percent}% in {rows[i][0]} compared to {rows[i-1][0]}.")
        elif diff < 0:
            insights.append(f"Sales dropped by {abs(percent)}% in {rows[i][0]} compared to {rows[i-1][0]}.")
        else:
            insights.append(f"Sales remained unchanged in {rows[i][0]} compared to {rows[i-1][0]}.")

    # Best and worst months
    best_month = max(rows, key=lambda x: x[1])
    worst_month = min(rows, key=lambda x: x[1])
    insights.append(f"Best performing month: {best_month[0]} with {best_month[1]} units.")
    insights.append(f"Lowest sales month: {worst_month[0]} with {worst_month[1]} units.")

    # Low sales alert
    low_sales_months = [r for r in rows if r[1] < 100]
    for r in low_sales_months:
        insights.append(f"Alert: Sales in {r[0]} were critically low at {r[1]} units!")

    return insights

# Home page
@app.route("/")
def index():
    products = execute_query("SELECT DISTINCT product FROM sales_data")
    products = [p[0] for p in products]
    return render_template("index.html", products=products)

@app.route("/sales-trend")
def sales_trend():
    product = request.args.get("product", "Laptop")
    months = int(request.args.get("months", 3))

    query = f"""
        SELECT strftime('%Y-%m', date) AS month, SUM(sales)
        FROM sales_data
        WHERE product = ? AND date >= date('now', '-{months} months')
        GROUP BY month
        ORDER BY month ASC
    """
    
    rows = execute_query(query, (product,))
    ...


    # Only keep the last 'months' rows dynamically
    if len(rows) > months:
        rows = rows[-months:]

    insights = generate_insights(rows) if rows else ["No sales data available."]

    return jsonify({
        "months": [r[0] for r in rows] if rows else [],
        "sales": [r[1] for r in rows] if rows else [],
        "insights": insights
    })

if __name__ == "__main__":
    app.run(debug=True)

#To Activate venv = .\.venv\Scripts\Activate.ps1

#git init
#git add .
#git commit -m "Initial commit: Generative SQL Analyst project"



#git remote add origin https://github.com/madhav4455/gen-sql-analyst.git
#git branch -M main
#git push -u origin main



## Check current remote URL
#git remote -v

# Update remote URL to new name
#git remote set-url origin https://github.com/your-username/madhav-sql-analyst.git

# Verify it
#git remote -v
