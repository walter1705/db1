from __future__ import annotations

from app.dao.connection import DatabaseConnection


class EquipoGrupoDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[dict]:
        query = """
            SELECT
                eg.id_equipo_grupo,
                eg.id_equipo,
                e.nombre AS equipo,
                eg.id_grupo,
                g.nombre_grupo
            FROM Equipo_Grupo eg
            INNER JOIN Equipo e ON e.id_equipo = eg.id_equipo
            INNER JOIN Grupo g ON g.id_grupo = eg.id_grupo
            ORDER BY g.nombre_grupo, e.nombre
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [
            {
                "id_equipo_grupo": int(row[0]),
                "id_equipo": int(row[1]),
                "equipo": str(row[2]),
                "id_grupo": int(row[3]),
                "grupo": str(row[4]),
            }
            for row in rows
        ]

    def crear(self, id_equipo: int, id_grupo: int) -> int:
        query = """
            INSERT INTO Equipo_Grupo (id_equipo, id_grupo)
            OUTPUT INSERTED.id_equipo_grupo
            VALUES (?, ?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_equipo, id_grupo))
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar(self, id_equipo_grupo: int, id_equipo: int, id_grupo: int) -> None:
        query = """
            UPDATE Equipo_Grupo
            SET id_equipo = ?, id_grupo = ?
            WHERE id_equipo_grupo = ?
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_equipo, id_grupo, id_equipo_grupo))
            connection.commit()

    def eliminar(self, id_equipo_grupo: int) -> None:
        query = "DELETE FROM Equipo_Grupo WHERE id_equipo_grupo = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_equipo_grupo,))
            connection.commit()
