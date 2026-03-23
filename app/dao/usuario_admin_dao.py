from __future__ import annotations

from app.dao.connection import DatabaseConnection


class UsuarioAdminDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def listar(self) -> list[dict]:
        query = """
            SELECT
                id_usuario,
                nombre_usuario,
                tipo_usuario,
                fecha_creacion
            FROM Usuario
            ORDER BY nombre_usuario
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            rows = cursor.execute(query).fetchall()

        return [
            {
                "id_usuario": int(row[0]),
                "nombre_usuario": str(row[1]),
                "tipo_usuario": str(row[2]),
                "fecha_creacion": row[3],
            }
            for row in rows
        ]

    def crear(self, nombre_usuario: str, contrasena_hash: str, tipo_usuario: str) -> int:
        query = """
            INSERT INTO Usuario (nombre_usuario, contrasena_hash, tipo_usuario)
            OUTPUT INSERTED.id_usuario
            VALUES (?, ?, ?)
        """
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre_usuario, contrasena_hash, tipo_usuario))
            row = cursor.fetchone()
            connection.commit()
        return int(row[0])

    def actualizar_rol(self, id_usuario: int, tipo_usuario: str) -> None:
        query = "UPDATE Usuario SET tipo_usuario = ? WHERE id_usuario = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (tipo_usuario, id_usuario))
            connection.commit()

    def actualizar_password(self, id_usuario: int, contrasena_hash: str) -> None:
        query = "UPDATE Usuario SET contrasena_hash = ? WHERE id_usuario = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (contrasena_hash, id_usuario))
            connection.commit()

    def eliminar(self, id_usuario: int) -> None:
        query = "DELETE FROM Usuario WHERE id_usuario = ?"
        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (id_usuario,))
            connection.commit()
