import sqlite3
from pathlib import Path

database_file = Path(__file__).resolve().parent.parent / "students.db"

def get_connection(database_path=None):
    if database_path is None:
        connection = sqlite3.connect(database_file)
    else:
        connection = sqlite3.connect(database_path)

    return connection


def init_db():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute('''CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL CHECK (LENGTH(TRIM(name)) > 0),
        course TEXT NOT NULL CHECK (LENGTH(TRIM(course)) > 0)
        )
        ''')
        connection.commit()
    finally:
        connection.close()


def get_database_path():
    return database_file

