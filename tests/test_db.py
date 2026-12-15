import pytest
from database.db import get_db, init_db, seed_db
import sqlite3
import os

@pytest.fixture(autouse=True)
def setup_database():
    # Use a test database or clean up spendly.db if needed, but let's test directly
    if os.path.exists('spendly.db'):
        os.remove('spendly.db')
    init_db()
    seed_db()
    yield
    if os.path.exists('spendly.db'):
        os.remove('spendly.db')

def test_get_db():
    conn = get_db()
    assert conn is not None
    # Check row factory
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users')
    row = cursor.fetchone()
    assert row['email'] == 'demo@spendly.com'
    conn.close()

def test_seed_db_idempotent():
    # Run seed_db again, should not duplicate
    seed_db()
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT count(*) FROM users')
    assert cursor.fetchone()[0] == 1
    cursor.execute('SELECT count(*) FROM expenses')
    assert cursor.fetchone()[0] == 8
    conn.close()

def test_foreign_key_constraint():
    conn = get_db()
    cursor = conn.cursor()
    with pytest.raises(sqlite3.IntegrityError):
        cursor.execute('''
            INSERT INTO expenses (user_id, amount, category, date, description)
            VALUES (?, ?, ?, ?, ?)
        ''', (999, 10.0, 'Food', '2026-12-01', 'Invalid user'))
        conn.commit()
    conn.close()

def test_unique_email_constraint():
    conn = get_db()
    cursor = conn.cursor()
    with pytest.raises(sqlite3.IntegrityError):
        cursor.execute('''
            INSERT INTO users (name, email, password_hash)
            VALUES (?, ?, ?)
        ''', ('Another', 'demo@spendly.com', 'hash'))
        conn.commit()
    conn.close()
