from fastapi import HTTPException
from ..cors.database import get_db_connection
from psycopg2.extras import RealDictCursor


def execute_query(query: str):
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="Database connection failed")

    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error executing SQL: {str(e)}")
    finally:
        cursor.close()
        conn.close()
