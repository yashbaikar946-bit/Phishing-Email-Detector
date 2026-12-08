
from app.database import get_db_connection


def get_latest_model_information():

    connection = get_db_connection()

    record = connection.execute(
        """
        SELECT *
        FROM model_information
        ORDER BY trained_at DESC
        LIMIT 1
        """
    ).fetchone()

    connection.close()

    return record


def get_all_model_information():

    connection = get_db_connection()

    records = connection.execute(
        """
        SELECT *
        FROM model_information
        ORDER BY trained_at DESC
        """
    ).fetchall()

    connection.close()

    return records
