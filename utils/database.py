import sqlite3


def create_database():

    conn = sqlite3.connect(
        "database/users.db"
    )

    cursor = conn.cursor()

    # USERS TABLE

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        full_name TEXT,

        email TEXT UNIQUE,

        password BLOB,

        created_at TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP

    )
    """)

    # PREDICTIONS TABLE

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_email TEXT,

        patient_name TEXT,

        age INTEGER,

        disease TEXT,

        result TEXT,

        confidence REAL,

        risk TEXT,

        created_at TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()

    conn.close()


create_database()
