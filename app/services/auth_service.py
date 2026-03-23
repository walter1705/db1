from __future__ import annotations

from app.dao.bitacora_dao import BitacoraDAO
from app.dao.usuario_dao import UsuarioDAO
from app.models.usuario import Usuario
from app.utils.security import SecurityDependencyError, verify_password
from app.utils.session import Session


class AuthenticationError(Exception):
    pass


class AuthService:
    def __init__(self, usuario_dao: UsuarioDAO, bitacora_dao: BitacoraDAO) -> None:
        self.usuario_dao = usuario_dao
        self.bitacora_dao = bitacora_dao

    def login(self, nombre_usuario: str, contrasena: str) -> Usuario:
        usuario = self.usuario_dao.obtener_por_nombre_usuario(nombre_usuario.strip())
        if usuario is None:
            raise AuthenticationError("Usuario o contraseña inválidos.")

        try:
            credenciales_validas = verify_password(contrasena, usuario.contrasena_hash)
        except SecurityDependencyError as exc:
            raise AuthenticationError(str(exc)) from exc

        if not credenciales_validas:
            raise AuthenticationError("Usuario o contraseña inválidos.")

        id_bitacora = self.bitacora_dao.registrar_ingreso(usuario.id_usuario)
        Session.start(usuario, id_bitacora)
        return usuario

    def logout(self) -> None:
        if Session.user is None or Session.bitacora_id is None:
            return

        self.bitacora_dao.registrar_salida(Session.bitacora_id)
        Session.clear()
