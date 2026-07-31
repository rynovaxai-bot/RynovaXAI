from database import conn, cursor


def add_message(user_id, role, message):
    cursor.execute(
        "INSERT INTO memory (user_id, role, message) VALUES (?, ?, ?)",
        (user_id, role, message),
    )
    conn.commit()


def get_context(user_id, limit=10):
    cursor.execute(
        """
        SELECT role, message
        FROM memory
        WHERE user_id=?
        ORDER BY id DESC
        LIMIT ?
        """,
        (user_id, limit),
    )

    rows = cursor.fetchall()
    rows.reverse()

    context = ""

    for role, message in rows:
        context += f"{role}: {message}\n"

    return context


def clear_memory(user_id):
    cursor.execute(
        "DELETE FROM memory WHERE user_id=?",
        (user_id,),
    )
    conn.commit()
