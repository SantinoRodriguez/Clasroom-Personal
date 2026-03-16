from pathlib import Path
from datetime import datetime
import shutil

from core.database_manager import DatabaseManager
from core.subject_manager import SubjectManager
from core.topic_manager import TopicManager


class MaterialManager:

    # Inicializa conexion y rutas
    def __init__(self):

        self.Database = DatabaseManager()
        self.Connection = self.Database.get_connection()
        self.Cursor = self.Database.get_cursor()
        self.SubjectManager = SubjectManager()
        self.TopicManager = TopicManager()

        ProjectRoot = Path(__file__).resolve().parent.parent
        self.DataPath = ProjectRoot / "data" / "escuela"

    # Obtiene el id de un tema
    def get_topic_id(self, SubjectName, TopicName):

        Query = """
        SELECT topics.id
        FROM topics
        JOIN subjects ON topics.subject_id = subjects.id
        WHERE subjects.name = ? AND topics.name = ?
        """

        self.Cursor.execute(Query, (SubjectName.title(), TopicName.title()))

        Result = self.Cursor.fetchone()

        if Result:
            return Result[0]

        return None

    # Crea carpeta del tipo de material
    def create_type_folder(self, SubjectName, Year, TopicName, MaterialType):

        FolderPath = self.DataPath / SubjectName / str(Year) / TopicName / MaterialType

        if not FolderPath.exists():
            FolderPath.mkdir(parents = True)

        return FolderPath

    # Genera nombre del archivo con plantilla academica
    def generate_file_name(self, Year, TopicName, MaterialType, FileExtension, OptionalTitle = None):

        Year = str(Year)
        TopicName = TopicName.title()
        MaterialType = MaterialType.title()

        if OptionalTitle:
            OptionalTitle = OptionalTitle.title()
            FileName = f"{Year} - {TopicName} - {OptionalTitle} - {MaterialType}{FileExtension}"
        else:
            FileName = f"{Year} - {TopicName} - {MaterialType}{FileExtension}"

        return FileName

    # Agrega un material al sistema
    def add_material(self, FilePath, SubjectName, Year, TopicName, MaterialType, OptionalTitle = None):

        FilePath = Path(FilePath)

        SubjectName = SubjectName.title()
        TopicName = TopicName.title()

        # Crear materia si no existe
        if not self.SubjectManager.subject_exists(SubjectName):
            self.SubjectManager.create_subject(SubjectName)

        # Crear carpeta del año
        self.SubjectManager.create_year_folder(SubjectName, Year)

        # Crear tema si no existe
        SubjectId = self.TopicManager.get_subject_id(SubjectName)

        if not self.TopicManager.topic_exists(SubjectId, TopicName):
            self.TopicManager.create_topic(SubjectName, Year, TopicName)

        TopicId = self.get_topic_id(SubjectName, TopicName)

        TopicId = self.get_topic_id(SubjectName, TopicName)

        if not TopicId:
            print("El Tema No Existe".title())
            return

        MaterialType = MaterialType.title()

        FolderPath = self.create_type_folder(
            SubjectName.title(),
            Year,
            TopicName.title(),
            MaterialType
        )

        FileExtension = FilePath.suffix

        NewFileName = self.generate_file_name(
            Year,
            TopicName,
            MaterialType,
            FileExtension,
            OptionalTitle
        )

        DestinationPath.parent.mkdir(parents = True, exist_ok = True)

        DestinationPath = self.ensure_unique_file(DestinationPath)

        shutil.move(FilePath, DestinationPath)

        shutil.move(FilePath, DestinationPath)

        DateAdded = datetime.now().strftime("%Y-%m-%d")

        Query = """
        INSERT INTO materials(topic_id, type, file_path, date_added)
        VALUES(?,?,?,?)
        """

        self.Cursor.execute(Query, (
            TopicId,
            MaterialType,
            str(DestinationPath),
            DateAdded
        ))

        self.Connection.commit()

        print("Material Agregado Correctamente".title())