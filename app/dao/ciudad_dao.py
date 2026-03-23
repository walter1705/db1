from __future__ import annotations

from app.dao.connection import DatabaseConnection


class CiudadDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[dict]:
        query = """
            SELECT
                c.id_ciudad,
                c.nombre,
                c.id_pais_anfitrion,
                p.nombre AS pais_anfitrion
            FROM Ciudad c
            INNER JOIN PaisAnfitrion p
                ON p.id_pais_anfitrion = c.id_pais_anfitrion
            ORDER BY c.nombre
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [
            {
                "id_ciudad": int(row[0]),
                "nombre": str(row[1]),
                "id_pais_anfitrion": int(row[2]),
                "pais_anfitrion": str(row[3]),
            }
            for row in rows
        ]

    def crear(self, nombre: str, id_pais_anfitrion: int) -> int:
        query = """
            INSERT INTO Ciudad (nombre, id_pais_anfitrion)
            OUTPUT INSERTED.id_ciudad
            VALUES (?, ?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, id_pais_anfitrion))
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar(self, id_ciudad: int, nombre: str, id_pais_anfitrion: int) -> None:
        query = """
            UPDATE Ciudad
            SET nombre = ?, id_pais_anfitrion = ?
            WHERE id_ciudad = ?
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, id_pais_anfitrion, id_ciudad))
            connection.commit()

    def eliminar(self, id_ciudad: int) -> None:
        query = "DELETE FROM Ciudad WHERE id_ciudad = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_ciudad,))
            connection.commit()
