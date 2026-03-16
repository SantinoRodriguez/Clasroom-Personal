import sqlite3
from pathlib import Path

DatabasePath = Path(__file__).resolve().parent / "school.db"


def get_connection():

    Connection = sqlite3.connect(DatabasePath)

    return Connection