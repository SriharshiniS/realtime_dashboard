import sqlite3

conn = sqlite3.connect("logs.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    value INTEGER,
    prediction INTEGER
)
""")

def insert_log(value, prediction):
    cursor.execute("INSERT INTO logs VALUES (?, ?)", (value, prediction))
    conn.commit()