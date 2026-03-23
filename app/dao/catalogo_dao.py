from __future__ import annotations

from app.dao.connection import DatabaseConnection


class CatalogoDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar_equipos(self) -> list[tuple[int, str]]:
        return self._fetch_id_nombre("SELECT id_equipo, nombre FROM Equipo ORDER BY nombre")

    def listar_confederaciones(self) -> list[tuple[int, str]]:
        return self._fetch_id_nombre(
            "SELECT id_confederacion, nombre FROM Confederacion ORDER BY nombre"
        )

    def listar_paises_anfitrion(self) -> list[tuple[int, str]]:
        return self._fetch_id_nombre(
            "SELECT id_pais_anfitrion, nombre FROM PaisAnfitrion ORDER BY nombre"
        )

    def listar_ciudades(self) -> list[tuple[int, str]]:
        query = """
            SELECT
                c.id_ciudad,
                CONCAT(c.nombre, ' (', p.nombre, ')') AS etiqueta
            FROM Ciudad c
            INNER JOIN PaisAnfitrion p
                ON p.id_pais_anfitrion = c.id_pais_anfitrion
            ORDER BY c.nombre
        """
        return self._fetch_id_nombre(query)

    def listar_estadios(self) -> list[tuple[int, str]]:
        query = """
            SELECT
                e.id_estadio,
                CONCAT(e.nombre, ' (', c.nombre, ')') AS etiqueta
            FROM Estadio e
            INNER JOIN Ciudad c
                ON c.id_ciudad = e.id_ciudad
            ORDER BY e.nombre
        """
        return self._fetch_id_nombre(query)

    def listar_grupos(self) -> list[tuple[int, str]]:
        query = """
            SELECT
                id_grupo,
                CONCAT('Grupo ', nombre_grupo) AS etiqueta
            FROM Grupo
            ORDER BY nombre_grupo
        """
        return self._fetch_id_nombre(query)

    def _fetch_id_nombre(self, query: str) -> list[tuple[int, str]]:
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()
        return [(int(row[0]), str(row[1])) for row in rows]
