import psycopg2

from src.config import (
    DB_HOST,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
    DB_PORT
)


def get_connection():

    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )


def save_prediction(
    age,
    income,
    spending,
    purchases,
    children,
    cluster,
    segment
):

    conn = None
    cursor = None

    try:

        conn = get_connection()
        cursor = conn.cursor()

        query = """
            INSERT INTO prediction_history (
                age,
                income,
                total_spending,
                total_purchases,
                children,
                cluster,
                segment
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                age,
                income,
                spending,
                purchases,
                children,
                cluster,
                segment
            )
        )

        conn.commit()

    except Exception as error:

        if conn:
            conn.rollback()

        raise error

    finally:

        if cursor:
            cursor.close()

        if conn:
            conn.close()


if __name__ == "__main__":

    try:

        conn = get_connection()

        print("Database connected successfully")

        conn.close()

    except Exception as error:

        print(f"Database connection failed: {error}")