import sqlite3
from datetime import datetime

def save_result(name, email, phone, score):
    conn = sqlite3.connect("interview_edge.db")
    c = conn.cursor()

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    c.execute("""
    INSERT INTO results (name, email, phone, date, time, score)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, email, phone, date, time, score))

    conn.commit()
    conn.close()