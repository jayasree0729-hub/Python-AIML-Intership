import sqlite3

def connect():
    return sqlite3.connect("students.db")

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS history
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT, answer TEXT)""")

def save_chat(question, answer):
    with connect() as con:
        con.execute("INSERT INTO history(question, answer) VALUES (?, ?)",
                    (question, answer))

def get_history():
    with connect() as con:
        return con.execute("SELECT id, question, answer FROM history ORDER BY id DESC").fetchall()
