
from app.database import get_db_connection
import json


def save_analysis(sender, subject, result):
    final = result["final_analysis"]
    rule = result["rule_analysis"]
    ml = result["ml_analysis"]

    indicators = {
        "sender": result["sender_analysis"],
        "rules": rule.get("findings", []),
        "urls": rule.get("urls", [])
    }

    connection = get_db_connection()

    connection.execute(
        """
        INSERT INTO analysis_history
        (sender_email, subject, risk_score, verdict,
         rule_score, ml_score, indicators)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            sender,
            subject,
            final["risk_score"],
            final["verdict"],
            final["rule_score"],
            final["ml_score"],
            json.dumps(indicators)
        )
    )

    connection.commit()
    connection.close()


def get_analysis_history():
    connection = get_db_connection()

    records = connection.execute(
        """
        SELECT * FROM analysis_history
        ORDER BY analyzed_at DESC
        """
    ).fetchall()

    connection.close()

    return records


def get_analysis_by_id(analysis_id):
    connection = get_db_connection()

    record = connection.execute(
        """
        SELECT * FROM analysis_history
        WHERE id = ?
        """,
        (analysis_id,)
    ).fetchone()

    connection.close()

    return record
