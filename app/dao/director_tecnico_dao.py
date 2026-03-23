from __future__ import annotations

from app.dao.connection import DatabaseConnection


class DirectorTecnicoDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[dict]:
        query = """
            SELECT
                dt.id_dt,
                dt.nombre,
                dt.nacionalidad,
                dt.fecha_nacimiento,
                dt.id_equipo,
                e.nombre AS equipo
            FROM DirectorTecnico dt
            INNER JOIN Equipo e
                ON e.id_equipo = dt.id_equipo
            ORDER BY dt.nombre
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [
            {
                "id_dt": int(row[0]),
                "nombre": str(row[1]),
                "nacionalidad": str(row[2]),
                "fecha_nacimiento": row[3],
                "id_equipo": int(row[4]),
                "equipo": str(row[5]),
            }
            for row in rows
        ]

    def crear(self, nombre: str, nacionalidad: str, fecha_nacimiento, id_equipo: int) -> int:
        query = """
            INSERT INTO DirectorTecnico (nombre, nacionalidad, fecha_nacimiento, id_equipo)
            OUTPUT INSERTED.id_dt
            VALUES (?, ?, ?, ?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre, nacionalidad, fecha_nacimiento, id_equipo))
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar(
        self,
        id_dt: int,
        nombre: str,
        nacionalidad: str,
        fecha_nacimiento,
        id_equipo: int,
    ) -> None:
        query = """
            UPDATE DirectorTecnico
            SET
                nombre = ?,
                nacionalidad = ?,
                fecha_nacimiento = ?,
                id_equipo = ?
            WHERE id_dt = ?
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                query,
                (nombre, nacionalidad, fecha_nacimiento, id_equipo, id_dt),
            )
            connection.commit()

    def eliminar(self, id_dt: int) -> None:
        query = "DELETE FROM DirectorTecnico WHERE id_dt = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_dt,))
            connection.commit()
