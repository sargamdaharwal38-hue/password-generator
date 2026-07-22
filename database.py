import sqlite3

def create_table():
    conn = sqlite3.connect("passwords.db")
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS passwords (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        generated_password TEXT NOT NULL
    )""")
    conn.commit()
    conn.close()

def save_password(pwd):
    conn = sqlite3.connect("passwords.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO passwords (generated_password) VALUES (?)", (pwd,))
    conn.commit()
    conn.close()

def fetch_passwords():
    conn = sqlite3.connect("passwords.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM passwords")
    data = cur.fetchall()
    conn.close()
    return data
