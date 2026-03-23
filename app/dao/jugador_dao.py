from __future__ import annotations

from app.dao.connection import DatabaseConnection


class JugadorDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self, id_equipo: int | None = None) -> list[dict]:
        query = """
            SELECT
                j.id_jugador,
                j.nombre,
                j.fecha_nacimiento,
                dbo.f_calcular_edad_jugador(j.fecha_nacimiento) AS edad,
                j.posicion,
                j.peso,
                j.estatura,
                j.valor_mercado,
                j.id_equipo,
                e.nombre AS equipo
            FROM Jugador j
            INNER JOIN Equipo e
                ON e.id_equipo = j.id_equipo
            WHERE (? IS NULL OR j.id_equipo = ?)
            ORDER BY e.nombre, j.nombre
        """

        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query, (id_equipo, id_equipo)).fetchall()

        results: list[dict] = []
        for row in rows:
            results.append(
                {
                    "id_jugador": int(row[0]),
                    "nombre": str(row[1]),
                    "fecha_nacimiento": row[2],
                    "edad": int(row[3]),
                    "posicion": str(row[4]),
                    "peso": float(row[5]),
                    "estatura": float(row[6]),
                    "valor_mercado": float(row[7]),
                    "id_equipo": int(row[8]),
                    "equipo": str(row[9]),
                }
            )
        return results

    def crear(
        self,
        nombre: str,
        fecha_nacimiento,
        posicion: str,
        peso: float,
        estatura: float,
        valor_mercado: float,
        id_equipo: int,
    ) -> int:
        query = """
            INSERT INTO Jugador
            (nombre, fecha_nacimiento, posicion, peso, estatura, valor_mercado, id_equipo)
            OUTPUT INSERTED.id_jugador
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                query,
                (
                    nombre,
                    fecha_nacimiento,
                    posicion,
                    peso,
                    estatura,
                    valor_mercado,
                    id_equipo,
                ),
            )
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar(
        self,
        id_jugador: int,
        nombre: str,
        fecha_nacimiento,
        posicion: str,
        peso: float,
        estatura: float,
        valor_mercado: float,
        id_equipo: int,
    ) -> None:
        query = """
            UPDATE Jugador
            SET
                nombre = ?,
                fecha_nacimiento = ?,
                posicion = ?,
                peso = ?,
                estatura = ?,
                valor_mercado = ?,
                id_equipo = ?
            WHERE id_jugador = ?
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                query,
                (
                    nombre,
                    fecha_nacimiento,
                    posicion,
                    peso,
                    estatura,
                    valor_mercado,
                    id_equipo,
                    id_jugador,
                ),
            )
            connection.commit()

    def eliminar(self, id_jugador: int) -> None:
        query = "DELETE FROM Jugador WHERE id_jugador = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_jugador,))
            connection.commit()
