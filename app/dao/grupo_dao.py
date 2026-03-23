from __future__ import annotations

from app.dao.connection import DatabaseConnection


class GrupoDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[dict]:
        query = "SELECT id_grupo, nombre_grupo FROM Grupo ORDER BY nombre_grupo"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [{"id_grupo": int(row[0]), "nombre_grupo": str(row[1])} for row in rows]

    def crear(self, nombre_grupo: str) -> int:
        query = """
            INSERT INTO Grupo (nombre_grupo)
            OUTPUT INSERTED.id_grupo
            VALUES (?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre_grupo,))
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar(self, id_grupo: int, nombre_grupo: str) -> None:
        query = "UPDATE Grupo SET nombre_grupo = ? WHERE id_grupo = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre_grupo, id_grupo))
            connection.commit()

    def eliminar(self, id_grupo: int) -> None:
        query = "DELETE FROM Grupo WHERE id_grupo = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_grupo,))
            connection.commit()
