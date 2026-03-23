from __future__ import annotations

from app.dao.connection import DatabaseConnection


class ConfederacionDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[dict]:
        query = """
            SELECT id_confederacion, nombre, siglas
            FROM Confederacion
            ORDER BY nombre
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [
            {
                "id_confederacion": int(row[0]),
                "nombre": str(row[1]),
                "siglas": str(row[2]),
            }
            for row in rows
        ]

    def crear(self, nombre: str, siglas: str) -> int:
        query = """
            INSERT INTO Confederacion (nombre, siglas)
            OUTPUT INSERTED.id_confederacion
            VALUES (?, ?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, siglas))
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar(self, id_confederacion: int, nombre: str, siglas: str) -> None:
        query = """
            UPDATE Confederacion
            SET nombre = ?, siglas = ?
            WHERE id_confederacion = ?
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, siglas, id_confederacion))
            connection.commit()

    def eliminar(self, id_confederacion: int) -> None:
        query = "DELETE FROM Confederacion WHERE id_confederacion = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_confederacion,))
            connection.commit()
