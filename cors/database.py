import psycopg2
from psycopg2.extras import RealDictCursor

from .config import DB_CONFIG


def get_db_connection():
    """Establish a PostgreSQL database connection."""
    try:
        return psycopg2.connect(**DB_CONFIG)
    except psycopg2.Error as e:
        print("Error connecting to PostgreSQL:", e)
        return None


def execute_query(query: str):
    """Executes a given SQL query and returns the result."""
    conn = get_db_connection()
    if conn is None:
        return []

    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.commit()
        return rows
    except psycopg2.Error as e:
        print("Error executing query:", e)
        return []
    finally:
        cursor.close()
        conn.close()
