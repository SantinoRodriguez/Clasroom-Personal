import sqlite3
from pathlib import Path

class DatabaseManager:

    # Inicializa la conexion con la base de datos
    def __init__(self):
        ProjectRoot = Path(__file__).resolve().parent.parent
        DatabasePath = ProjectRoot / "database" / "school.db"
        self.Connection = sqlite3.connect(DatabasePath)
        self.Cursor = self.Connection.cursor()

    # Crea todas las tablas necesarias
    def create_tables(self):

        # Tabla de materias
        self.Cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            created_at TEXT
        )
        """)

        # Tabla de temas
        self.Cursor.execute("""
        CREATE TABLE IF NOT EXISTS topics(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_id INTEGER,
            name TEXT NOT NULL,
            created_at TEXT,
            FOREIGN KEY(subject_id) REFERENCES subjects(id)
        )
        """)

        # Tabla de materiales
        self.Cursor.execute("""
        CREATE TABLE IF NOT EXISTS materials(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_id INTEGER,
            type TEXT,
            file_path TEXT,
            date_added TEXT,
            FOREIGN KEY(topic_id) REFERENCES topics(id)
        )
        """)

        # Tabla de tareas
        self.Cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_id INTEGER,
            title TEXT,
            due_date TEXT,
            status TEXT,
            FOREIGN KEY(subject_id) REFERENCES subjects(id)
        )
        """)

        self.Connection.commit()

    # Devuelve la conexion activa
    def get_connection(self):
        return self.Connection

    # Devuelve el cursor
    def get_cursor(self):
        return self.Cursor