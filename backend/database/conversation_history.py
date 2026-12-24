from database.connection import get_connection


def save_message(role, message):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO conversations (role, message)
            VALUES (?, ?)
            """,
            (role, message)
        )
        connection.commit()
        return cursor.lastrowid


def get_history(limit=50):
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT id, role, message, created_at
            FROM conversations
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    return [dict(row) for row in reversed(rows)]


def clear_history():
    with get_connection() as connection:
        connection.execute("DELETE FROM conversations")
        connection.commit()

    return True