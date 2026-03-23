from __future__ import annotations

from app.dao.connection import DatabaseConnection
from app.models.usuario import Usuario


class UsuarioDAO:
    def __init__(self, database: DatabaseConnection) -> None:
        self.database = database

    def obtener_por_nombre_usuario(self, nombre_usuario: str) -> Usuario | None:
        query = """
            SELECT
                id_usuario,
                nombre_usuario,
                contrasena_hash,
                tipo_usuario,
                fecha_creacion
            FROM Usuario
            WHERE nombre_usuario = ?
        """

        with self.database.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(query, (nombre_usuario,))
            row = cursor.fetchone()

        if row is None:
            return None

        return Usuario(
            id_usuario=row[0],
            nombre_usuario=row[1],
            contrasena_hash=row[2],
            tipo_usuario=row[3],
            fecha_creacion=row[4],
        )
