from __future__ import annotations

from datetime import date, datetime, time

from app.dao.connection import DatabaseConnection


class ReporteDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def bitacora_por_rango(self, desde: date, hasta: date) -> list[tuple]:
        inicio = datetime.combine(desde, time.min)
        fin = datetime.combine(hasta, time.max)
        query = """
            SELECT
                b.id_registro,
                u.nombre_usuario,
                u.tipo_usuario,
                b.fecha_hora_ingreso,
                b.fecha_hora_salida
            FROM Bitacora b
            INNER JOIN Usuario u ON u.id_usuario = b.id_usuario
            WHERE b.fecha_hora_ingreso BETWEEN ? AND ?
            ORDER BY b.fecha_hora_ingreso DESC
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query, (inicio, fin)).fetchall()
        return [tuple(row) for row in rows]

    def jugadores_filtrados(
        self,
        peso_min: float | None,
        peso_max: float | None,
        estatura_min: float | None,
        estatura_max: float | None,
        id_equipo: int | None,
    ) -> list[tuple]:
        query = """
            SELECT
                j.nombre,
                e.nombre AS equipo,
                j.posicion,
                j.peso,
                j.estatura,
                j.valor_mercado
            FROM Jugador j
            INNER JOIN Equipo e ON e.id_equipo = j.id_equipo
            WHERE
                (? IS NULL OR j.peso >= ?)
                AND (? IS NULL OR j.peso <= ?)
                AND (? IS NULL OR j.estatura >= ?)
                AND (? IS NULL OR j.estatura <= ?)
                AND (? IS NULL OR j.id_equipo = ?)
            ORDER BY e.nombre, j.nombre
        """
        params = (
            peso_min,
            peso_min,
            peso_max,
            peso_max,
            estatura_min,
            estatura_min,
            estatura_max,
            estatura_max,
            id_equipo,
            id_equipo,
        )
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query, params).fetchall()
        return [tuple(row) for row in rows]

    def valor_equipos_por_confederacion(self) -> list[tuple]:
        query = """
            SELECT
                c.nombre AS confederacion,
                e.nombre AS equipo,
                ISNULL(SUM(j.valor_mercado), 0) AS valor_total_jugadores
            FROM Equipo e
            INNER JOIN Confederacion c ON c.id_confederacion = e.id_confederacion
            LEFT JOIN Jugador j ON j.id_equipo = e.id_equipo
            GROUP BY c.nombre, e.nombre
            ORDER BY c.nombre, valor_total_jugadores DESC
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()
        return [tuple(row) for row in rows]

    def equipos_por_pais_anfitrion(self) -> list[tuple]:
        query = """
            SELECT DISTINCT
                p.nombre AS pais_anfitrion,
                e.nombre AS equipo
            FROM PaisAnfitrion p
            INNER JOIN Ciudad c ON c.id_pais_anfitrion = p.id_pais_anfitrion
            INNER JOIN Estadio es ON es.id_ciudad = c.id_ciudad
            INNER JOIN Partido pa ON pa.id_estadio = es.id_estadio
            INNER JOIN Equipo e ON e.id_equipo IN (pa.id_equipo_local, pa.id_equipo_visitante)
            ORDER BY p.nombre, e.nombre
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()
        return [tuple(row) for row in rows]
