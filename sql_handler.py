import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

def run_sql_query(intent):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if intent == "pending_orders":
        query = """
        SELECT COUNT(*) AS pending_orders
        FROM orders
        WHERE order_status = 'Pending';
        """

    elif intent == "orders_by_country":
        query = """
        SELECT c.country, COUNT(o.order_id) AS total_orders
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY c.country;
        """

    elif intent == "revenue_by_month":
        query = """
        SELECT MONTH(order_date) AS month,
               SUM(total_amount) AS revenue
        FROM orders
        GROUP BY MONTH(order_date);
        """

    else:
        cursor.close()
        conn.close()
        return None

    cursor.execute(query)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result
