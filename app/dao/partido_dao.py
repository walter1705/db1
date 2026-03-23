from __future__ import annotations

from app.dao.connection import DatabaseConnection


class PartidoDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[dict]:
        query = """
            SELECT
                p.id_partido,
                p.fecha_hora,
                p.id_estadio,
                es.nombre AS estadio,
                p.id_grupo,
                g.nombre_grupo,
                p.id_equipo_local,
                el.nombre AS equipo_local,
                p.id_equipo_visitante,
                ev.nombre AS equipo_visitante,
                p.goles_local,
                p.goles_visitante
            FROM Partido p
            INNER JOIN Estadio es ON es.id_estadio = p.id_estadio
            INNER JOIN Grupo g ON g.id_grupo = p.id_grupo
            INNER JOIN Equipo el ON el.id_equipo = p.id_equipo_local
            INNER JOIN Equipo ev ON ev.id_equipo = p.id_equipo_visitante
            ORDER BY p.fecha_hora
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [
            {
                "id_partido": int(row[0]),
                "fecha_hora": row[1],
                "id_estadio": int(row[2]),
                "estadio": str(row[3]),
                "id_grupo": int(row[4]),
                "grupo": str(row[5]),
                "id_equipo_local": int(row[6]),
                "equipo_local": str(row[7]),
                "id_equipo_visitante": int(row[8]),
                "equipo_visitante": str(row[9]),
                "goles_local": int(row[10]),
                "goles_visitante": int(row[11]),
            }
            for row in rows
        ]

    def crear(
        self,
        fecha_hora,
        id_estadio: int,
        id_grupo: int,
        id_equipo_local: int,
        id_equipo_visitante: int,
        goles_local: int,
        goles_visitante: int,
    ) -> int:
        query = """
            INSERT INTO Partido
            (fecha_hora, id_estadio, id_grupo, id_equipo_local, id_equipo_visitante, goles_local, goles_visitante)
            OUTPUT INSERTED.id_partido
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                query,
                (
                    fecha_hora,
                    id_estadio,
                    id_grupo,
                    id_equipo_local,
                    id_equipo_visitante,
                    goles_local,
                    goles_visitante,
                ),
            )
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar(
        self,
        id_partido: int,
        fecha_hora,
        id_estadio: int,
        id_grupo: int,
        id_equipo_local: int,
        id_equipo_visitante: int,
        goles_local: int,
        goles_visitante: int,
    ) -> None:
        query = """
            UPDATE Partido
            SET
                fecha_hora = ?,
                id_estadio = ?,
                id_grupo = ?,
                id_equipo_local = ?,
                id_equipo_visitante = ?,
                goles_local = ?,
                goles_visitante = ?
            WHERE id_partido = ?
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                query,
                (
                    fecha_hora,
                    id_estadio,
                    id_grupo,
                    id_equipo_local,
                    id_equipo_visitante,
                    goles_local,
                    goles_visitante,
                    id_partido,
                ),
            )
            connection.commit()

    def eliminar(self, id_partido: int) -> None:
        query = "DELETE FROM Partido WHERE id_partido = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_partido,))
            connection.commit()
