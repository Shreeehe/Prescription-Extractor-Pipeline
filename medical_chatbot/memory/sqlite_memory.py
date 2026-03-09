import sqlite3
import json

DB_FILE = 'prescriptions.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS prescriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            medicines TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def insert_prescription(medicines: list) -> int:
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    medicines_json = json.dumps(medicines)
    cursor.execute('INSERT INTO prescriptions (medicines) VALUES (?)', (medicines_json,))
    record_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return record_id

def get_prescription(record_id: int) -> list:
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT medicines FROM prescriptions WHERE id = ?', (record_id,))
    result = cursor.fetchone()
    conn.close()
    if result:
        return json.loads(result[0])
    return []

def get_all_prescriptions() -> dict:
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT id, medicines FROM prescriptions')
    results = cursor.fetchall()
    conn.close()
    return {row[0]: json.loads(row[1]) for row in results}
