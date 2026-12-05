import sqlite3

def create_db():
    conn = sqlite3.connect("interview_edge.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        date TEXT,
        time TEXT,
        score INTEGER
    )
    """)

    conn.commit()
    conn.close()