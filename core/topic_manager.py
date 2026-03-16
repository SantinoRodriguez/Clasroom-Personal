from pathlib import Path
from datetime import datetime

from core.database_manager import DatabaseManager


class TopicManager:

    # Inicializa la conexion y rutas
    def __init__(self):

        self.Database = DatabaseManager()
        self.Connection = self.Database.get_connection()
        self.Cursor = self.Database.get_cursor()

        ProjectRoot = Path(__file__).resolve().parent.parent
        self.DataPath = ProjectRoot / "data" / "escuela"

    # Obtiene el id de una materia
    def get_subject_id(self, SubjectName):

        Query = "SELECT id FROM subjects WHERE name = ?"
        self.Cursor.execute(Query, (SubjectName.title(),))

        Result = self.Cursor.fetchone()

        if Result:
            return Result[0]

        return None

    # Verifica si un tema ya existe
    def topic_exists(self, SubjectId, TopicName):

        Query = """
        SELECT id FROM topics
        WHERE subject_id = ? AND name = ?
        """

        self.Cursor.execute(Query, (SubjectId, TopicName.title()))

        Result = self.Cursor.fetchone()

        if Result:
            return True

        return False

    # Crea un nuevo tema
    def create_topic(self, SubjectName, Year, TopicName):

        SubjectName = SubjectName.title()
        TopicName = TopicName.title()
        Year = str(Year)

        SubjectId = self.get_subject_id(SubjectName)

        if not SubjectId:
            print("La Materia No Existe".title())
            return

        if self.topic_exists(SubjectId, TopicName):
            print("El Tema Ya Existe".title())
            return

        CreatedAt = datetime.now().strftime("%Y-%m-%d")

        Query = """
        INSERT INTO topics(subject_id, name, created_at)
        VALUES(?,?,?)
        """

        self.Cursor.execute(Query, (SubjectId, TopicName, CreatedAt))
        self.Connection.commit()

        self.create_topic_folder(SubjectName, Year, TopicName)

        print("Tema Creado Correctamente".title())

    # Crea la carpeta del tema
    def create_topic_folder(self, SubjectName, Year, TopicName):

        TopicPath = self.DataPath / SubjectName / Year / TopicName

        if not TopicPath.exists():
            TopicPath.mkdir(parents = True)

    # Lista los temas de una materia
    def list_topics(self, SubjectName):

        SubjectId = self.get_subject_id(SubjectName)

        if not SubjectId:
            print("Materia No Encontrada".title())
            return

        Query = """
        SELECT name FROM topics
        WHERE subject_id = ?
        """

        self.Cursor.execute(Query, (SubjectId,))

        Topics = self.Cursor.fetchall()

        for Topic in Topics:
            print(Topic[0])