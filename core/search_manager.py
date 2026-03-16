from database.connection import get_connection


class SearchManager:

    def __init__(self):
        self.Connection = get_connection()

    def search_materials(self, Keyword):

        Cursor = self.Connection.cursor()

        Query = """
        SELECT
            subjects.name,
            topics.name,
            materials.type,
            materials.file_path
        FROM materials
        JOIN topics ON materials.topic_id = topics.id
        JOIN subjects ON topics.subject_id = subjects.id
        WHERE topics.name LIKE ?
        OR materials.file_path LIKE ?
        """

        Cursor.execute(Query, (f"%{Keyword}%", f"%{Keyword}%"))

        Results = Cursor.fetchall()

        return Results