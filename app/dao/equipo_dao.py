from __future__ import annotations

from app.dao.connection import DatabaseConnection
from app.models.equipo import Equipo


class EquipoDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[Equipo]:
        query = """
            SELECT
                e.id_equipo,
                e.nombre,
                e.pais,
                e.valor_total_equipo,
                e.id_confederacion,
                c.nombre AS nombre_confederacion
            FROM Equipo e
            INNER JOIN Confederacion c
                ON c.id_confederacion = e.id_confederacion
            ORDER BY e.nombre
        """

        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [
            Equipo(
                id_equipo=row[0],
                nombre=row[1],
                pais=row[2],
                valor_total_equipo=float(row[3]),
                id_confederacion=row[4],
                nombre_confederacion=row[5],
            )
            for row in rows
        ]

    def listar_confederaciones(self) -> list[tuple[int, str]]:
        query = """
            SELECT id_confederacion, nombre
            FROM Confederacion
            ORDER BY nombre
        """

        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [(int(row[0]), str(row[1])) for row in rows]

    def crear(self, nombre: str, pais: str, id_confederacion: int) -> int:
        query = """
            INSERT INTO Equipo (nombre, pais, id_confederacion)
            OUTPUT INSERTED.id_equipo
            VALUES (?, ?, ?)
        """

        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, pais, id_confederacion))
            row = cursor.fetchone()
            connection.commit()

        return int(row[0])

    def actualizar(self, id_equipo: int, nombre: str, pais: str, id_confederacion: int) -> None:
        query = """
            UPDATE Equipo
            SET nombre = ?, pais = ?, id_confederacion = ?
            WHERE id_equipo = ?
        """

        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, pais, id_confederacion, id_equipo))
            connection.commit()

    def eliminar(self, id_equipo: int) -> None:
        query = "DELETE FROM Equipo WHERE id_equipo = ?"

        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_equipo,))
            connection.commit()
