from __future__ import annotations

from app.dao.connection import DatabaseConnection


class BitacoraDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def registrar_ingreso(self, id_usuario: int) -> int:
        query = """
            INSERT INTO Bitacora (id_usuario, fecha_hora_ingreso)
            OUTPUT INSERTED.id_registro
            VALUES (?, GETDATE())
        """

        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_usuario,))
            row = cursor.fetchone()
            connection.commit()

        return int(row[0])

    def registrar_salida(self, id_registro: int) -> None:
        query = """
            UPDATE Bitacora
            SET fecha_hora_salida = GETDATE()
            WHERE id_registro = ?
              AND fecha_hora_salida IS NULL
        """

        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_registro,))
            connection.commit()
