# import sqlite3
# from contextlib import closing

# DB_FILE = "todo.db"

# def get_connection():
#     conn = sqlite3.connect(DB_FILE)
#     conn.row_factory = sqlite3.Row
#     return conn

# def init_db():
#     with closing(get_connection()) as conn:
#         cur = conn.cursor()
#         # Users table
#         cur.execute("""
#         CREATE TABLE IF NOT EXISTS users (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             username TEXT UNIQUE,
#             password TEXT
#         )""")
#         # Add default user
#         cur.execute("INSERT OR IGNORE INTO users(username, password) VALUES (?, ?)", ("admin", "admin"))
#         # Tasks table
#         cur.execute("""
#         CREATE TABLE IF NOT EXISTS tasks (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             title TEXT NOT NULL,
#             done INTEGER NOT NULL DEFAULT 0,
#             created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#         )""")
#         conn.commit()

# def validate_user(username, password):
#     with closing(get_connection()) as conn:
#         cur = conn.cursor()
#         cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
#         return cur.fetchone() is not None

# def get_tasks():
#     with closing(get_connection()) as conn:
#         cur = conn.cursor()
#         cur.execute("SELECT * FROM tasks ORDER BY created_at DESC")
#         rows = cur.fetchall()
#         return [dict(row) for row in rows]

# def add_task(title):
#     with closing(get_connection()) as conn:
#         cur = conn.cursor()
#         cur.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
#         conn.commit()
#         return cur.lastrowid

# def delete_task(task_id):
#     with closing(get_connection()) as conn:
#         cur = conn.cursor()
#         cur.execute("DELETE FROM tasks WHERE id=?", (task_id,))
#         conn.commit()

# def toggle_task(task_id):
#     with closing(get_connection()) as conn:
#         cur = conn.cursor()
#         cur.execute("UPDATE tasks SET done = CASE WHEN done=0 THEN 1 ELSE 0 END WHERE id=?", (task_id,))
#         conn.commit()




import sqlite3
from contextlib import closing

DB_FILE = "todo.db"

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        # Users table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )""")
        
        # Add 4 team members with same password 'admin123'
        team_members = [
            ("admin", "admin123"),
            ("aditya", "admin123"),
            ("abhishek", "admin123"),
            ("abdul", "admin123")
        ]
        for username, password in team_members:
            cur.execute("INSERT OR IGNORE INTO users(username, password) VALUES (?, ?)", (username, password))
        
        # Tasks table
        cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        conn.commit()

def validate_user(username, password):
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        return cur.fetchone() is not None

def get_tasks():
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM tasks ORDER BY created_at DESC")
        rows = cur.fetchall()
        return [dict(row) for row in rows]

def add_task(title):
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        conn.commit()
        return cur.lastrowid

def delete_task(task_id):
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        conn.commit()

def toggle_task(task_id):
    with closing(get_connection()) as conn:
        cur = conn.cursor()
        cur.execute("UPDATE tasks SET done = CASE WHEN done=0 THEN 1 ELSE 0 END WHERE id=?", (task_id,))
        conn.commit()
