import sqlite3
import os
from werkzeug.security import generate_password_hash

DB_NAME = 'spendly.db'

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

def init_db():
    conn = get_db()
    with conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT DEFAULT (datetime('now'))
            )
        ''')
        conn.execute('''
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL,
                description TEXT,
                created_at TEXT DEFAULT (datetime('now')),
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
    conn.close()

def seed_db():
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE email = ?', ('demo@spendly.com',)).fetchone()
    if user:
        conn.close()
        return

    password_hash = generate_password_hash('demo123')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO users (name, email, password_hash)
        VALUES (?, ?, ?)
    ''', ('Demo User', 'demo@spendly.com', password_hash))
    user_id = cursor.lastrowid

    expenses = [
        (user_id, 15.50, 'Food', '2026-12-01', 'Lunch'),
        (user_id, 50.00, 'Transport', '2026-12-02', 'Gas'),
        (user_id, 120.00, 'Bills', '2026-12-03', 'Internet'),
        (user_id, 80.00, 'Health', '2026-12-04', 'Doctor'),
        (user_id, 25.00, 'Entertainment', '2026-12-05', 'Movie'),
        (user_id, 45.00, 'Shopping', '2026-12-06', 'Clothes'),
        (user_id, 10.00, 'Other', '2026-12-07', 'Coffee'),
        (user_id, 30.00, 'Food', '2026-12-08', 'Dinner')
    ]

    cursor.executemany('''
        INSERT INTO expenses (user_id, amount, category, date, description)
        VALUES (?, ?, ?, ?, ?)
    ''', expenses)

    conn.commit()
    conn.close()
