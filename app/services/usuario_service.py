from __future__ import annotations

from app.dao.usuario_admin_dao import UsuarioAdminDAO
from app.services.base_service import BaseService, ValidationError
from app.utils.security import hash_password


VALID_USER_ROLES = {"Administrador", "Tradicional", "Esporadico"}


class UsuarioService(BaseService):
    def __init__(self, usuario_admin_dao: UsuarioAdminDAO) -> None:
        self.usuario_admin_dao = usuario_admin_dao

    def listar(self) -> list[dict]:
        self.require_query()
        return self.usuario_admin_dao.listar()

    def crear(self, nombre_usuario: str, password_plano: str, tipo_usuario: str) -> int:
        self.require_manage_users()
        self._validar_creacion(nombre_usuario, password_plano, tipo_usuario)
        return self.usuario_admin_dao.crear(
            nombre_usuario.strip(),
            hash_password(password_plano),
            tipo_usuario,
        )

    def actualizar_rol(self, id_usuario: int, tipo_usuario: str) -> None:
        self.require_manage_users()
        self._validar_rol(tipo_usuario)
        self.usuario_admin_dao.actualizar_rol(id_usuario, tipo_usuario)

    def actualizar_password(self, id_usuario: int, password_plano: str) -> None:
        self.require_manage_users()
        if len(password_plano) < 6:
            raise ValidationError("La contraseña debe tener al menos 6 caracteres.")
        self.usuario_admin_dao.actualizar_password(id_usuario, hash_password(password_plano))

    def eliminar(self, id_usuario: int) -> None:
        self.require_manage_users()
        self.usuario_admin_dao.eliminar(id_usuario)

    @staticmethod
    def _validar_creacion(nombre_usuario: str, password_plano: str, tipo_usuario: str) -> None:
        if not nombre_usuario.strip():
            raise ValidationError("El nombre de usuario es obligatorio.")
        if len(password_plano) < 6:
            raise ValidationError("La contraseña debe tener al menos 6 caracteres.")
        UsuarioService._validar_rol(tipo_usuario)

    @staticmethod
    def _validar_rol(tipo_usuario: str) -> None:
        if tipo_usuario not in VALID_USER_ROLES:
            raise ValidationError("El rol seleccionado no es válido.")
