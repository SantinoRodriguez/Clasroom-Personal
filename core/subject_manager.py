from pathlib import Path
from datetime import datetime

from core.database_manager import DatabaseManager


class SubjectManager:

    # Inicializa conexiones y rutas del proyecto
    def __init__(self):

        self.Database = DatabaseManager()
        self.Connection = self.Database.get_connection()
        self.Cursor = self.Database.get_cursor()

        ProjectRoot = Path(__file__).resolve().parent.parent
        self.DataPath = ProjectRoot / "data" / "escuela"

    # Verifica si una materia ya existe
    def subject_exists(self, SubjectName):

        Query = "SELECT id FROM subjects WHERE name = ?"
        self.Cursor.execute(Query, (SubjectName,))

        Result = self.Cursor.fetchone()

        if Result:
            return True

        return False

    # Crea una nueva materia
    def create_subject(self, SubjectName):

        SubjectName = SubjectName.title()

        if self.subject_exists(SubjectName):
            print("La Materia Ya Existe".title())
            return

        CreatedAt = datetime.now().strftime("%Y-%m-%d")

        Query = """
        INSERT INTO subjects(name, created_at)
        VALUES(?,?)
        """

        self.Cursor.execute(Query, (SubjectName, CreatedAt))
        self.Connection.commit()

        self.create_subject_folder(SubjectName)

        print("Materia Creada Correctamente".title())

    # Crea la carpeta física de la materia
    def create_subject_folder(self, SubjectName):

        SubjectPath = self.DataPath / SubjectName

        if not SubjectPath.exists():
            SubjectPath.mkdir(parents = True)

    # Crea la carpeta del año académico
    def create_year_folder(self, SubjectName, Year):

        SubjectName = SubjectName.title()
        Year = str(Year)

        YearPath = self.DataPath / SubjectName / Year

        if not YearPath.exists():
            YearPath.mkdir(parents = True)

        return YearPath

    # Lista todas las materias
    def list_subjects(self):

        Query = "SELECT name FROM subjects"

        self.Cursor.execute(Query)

        Subjects = self.Cursor.fetchall()

        for Subject in Subjects:
            print(Subject[0])