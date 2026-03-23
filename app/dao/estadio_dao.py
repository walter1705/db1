from __future__ import annotations

from app.dao.connection import DatabaseConnection


class EstadioDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[dict]:
        query = """
            SELECT
                e.id_estadio,
                e.nombre,
                e.capacidad,
                e.id_ciudad,
                c.nombre AS ciudad,
                p.nombre AS pais_anfitrion
            FROM Estadio e
            INNER JOIN Ciudad c ON c.id_ciudad = e.id_ciudad
            INNER JOIN PaisAnfitrion p ON p.id_pais_anfitrion = c.id_pais_anfitrion
            ORDER BY e.nombre
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [
            {
                "id_estadio": int(row[0]),
                "nombre": str(row[1]),
                "capacidad": int(row[2]),
                "id_ciudad": int(row[3]),
                "ciudad": str(row[4]),
                "pais_anfitrion": str(row[5]),
            }
            for row in rows
        ]

    def crear(self, nombre: str, capacidad: int, id_ciudad: int) -> int:
        query = """
            INSERT INTO Estadio (nombre, capacidad, id_ciudad)
            OUTPUT INSERTED.id_estadio
            VALUES (?, ?, ?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, capacidad, id_ciudad))
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar(self, id_estadio: int, nombre: str, capacidad: int, id_ciudad: int) -> None:
        query = """
            UPDATE Estadio
            SET nombre = ?, capacidad = ?, id_ciudad = ?
            WHERE id_estadio = ?
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, capacidad, id_ciudad, id_estadio))
            connection.commit()

    def eliminar(self, id_estadio: int) -> None:
        query = "DELETE FROM Estadio WHERE id_estadio = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_estadio,))
            connection.commit()
