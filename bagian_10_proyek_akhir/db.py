import sqlite3

DB_NAME = "task.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS tugas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT,
        status TEXT
    )""")
    conn.commit()
    conn.close()

def tambah_tugas(nama):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO tugas (nama, status) VALUES (?, ?)", (nama, "belum"))
    conn.commit()
    conn.close()

def ambil_tugas(keyword=None, status=None):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    query = "SELECT * FROM tugas WHERE 1=1"
    params = []
    if keyword:
        query += " AND nama LIKE ?"
        params.append(f"%{keyword}%")
    if status:
        query += " AND status=?"
        params.append(status)
    c.execute(query, params)
    data = c.fetchall()
    conn.close()
    return data

def ubah_status(id, status):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("UPDATE tugas SET status=? WHERE id=?", (status, id))
    conn.commit()
    conn.close()

def hapus_tugas(id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("DELETE FROM tugas WHERE id=?", (id,))
    conn.commit()
    conn.close()
