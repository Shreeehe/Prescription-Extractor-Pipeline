import sqlite3

DB_NAME = "medical_memory.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS memory(
                   if integer PRIMARY KEY AUTOINCREMENT,
                   summary TEXT,)
    ''')

    conn.commit()
    conn.close()


def save_memory(summary):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO memory (summary) VALUES (?)
    ''', (summary,))
    conn.commit()
    conn.close()