
from werkzeug.security import generate_password_hash, check_password_hash

from app.database import get_db_connection


def initialize_admin_table():

    connection = get_db_connection()

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    connection.commit()
    connection.close()


def create_admin(username, password):

    initialize_admin_table()

    password_hash = generate_password_hash(password)

    connection = get_db_connection()

    try:
        connection.execute(
            """
            INSERT INTO admins (username, password_hash)
            VALUES (?, ?)
            """,
            (username, password_hash)
        )

        connection.commit()
        return True

    except Exception:
        return False

    finally:
        connection.close()


def verify_admin(username, password):

    initialize_admin_table()

    connection = get_db_connection()

    admin = connection.execute(
        """
        SELECT *
        FROM admins
        WHERE username = ?
        """,
        (username,)
    ).fetchone()

    connection.close()

    if admin and check_password_hash(
        admin["password_hash"],
        password
    ):
        return True

    return False
