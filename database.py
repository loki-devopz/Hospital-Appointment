"""
Database Module
Handles SQLite connection and table creation.
"""

import sqlite3

# Database file name
DB_NAME = "hospital.db"


def get_connection():
    """Create and return a database connection."""

    conn = sqlite3.connect(DB_NAME)

    # Make SQLite enforce foreign keys
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def create_tables():
    """Create doctors, patients, and appointments tables if they do not exist."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            specialization TEXT NOT NULL,
            fee REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            doctor_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Booked',
            FOREIGN KEY (patient_id) REFERENCES patients (id),
            FOREIGN KEY (doctor_id) REFERENCES doctors (id)
        )
    """)

    conn.commit()
    conn.close()

    print("Database ready!")


# Test the file directly
if __name__ == "__main__":
    create_tables()