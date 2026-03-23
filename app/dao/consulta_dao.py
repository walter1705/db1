from __future__ import annotations

from app.dao.connection import DatabaseConnection


class ConsultaDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def jugador_mas_costoso_por_confederacion(self) -> list[tuple]:
        return self._execute_sp("EXEC sp_jugador_mas_costoso_por_confederacion")

    def partidos_por_estadio(self, id_estadio: int) -> list[tuple]:
        return self._execute_sp("EXEC sp_partidos_por_estadio ?", (id_estadio,))

    def equipo_mas_costoso_por_pais(self) -> list[tuple]:
        return self._execute_sp("EXEC sp_equipo_mas_costoso_por_pais_anfitrion")

    def jugadores_menores_21(self) -> list[tuple]:
        return self._execute_sp("EXEC sp_jugadores_menores_21")

    def _execute_sp(self, query: str, params: tuple | None = None) -> list[tuple]:
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query, params or ()).fetchall()
        return [tuple(row) for row in rows]
