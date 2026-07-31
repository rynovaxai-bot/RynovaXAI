import sqlite3

DB_NAME = "memory.db"


def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    role TEXT,
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS user_profile(
    user_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT,
    age TEXT,
    favorite_color TEXT
)
""")

conn.commit()
