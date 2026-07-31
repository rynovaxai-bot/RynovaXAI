from database import conn, cursor


def save_name(user_id, name):
    cursor.execute("""
    INSERT INTO user_profile(user_id,name)
    VALUES(?,?)
    ON CONFLICT(user_id)
    DO UPDATE SET name=excluded.name
    """,(user_id,name))
    conn.commit()


def get_name(user_id):
    cursor.execute(
        "SELECT name FROM user_profile WHERE user_id=?",
        (user_id,)
    )

    row = cursor.fetchone()

    if row:
        return row[0]

    return None
