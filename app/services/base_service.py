from __future__ import annotations

from app.utils.session import Session


class ServiceError(Exception):
    pass


class AuthorizationError(ServiceError):
    pass


class ValidationError(ServiceError):
    pass


CRUD_ROLES = {"Administrador", "Tradicional"}
QUERY_ROLES = {"Administrador", "Tradicional", "Esporadico"}
USER_ADMIN_ROLES = {"Administrador"}


class BaseService:
    @staticmethod
    def current_role() -> str:
        if Session.user is None:
            raise AuthorizationError("No hay una sesión activa.")
        return Session.user.tipo_usuario

    @classmethod
    def can_crud(cls) -> bool:
        return cls.current_role() in CRUD_ROLES

    @classmethod
    def can_query(cls) -> bool:
        return cls.current_role() in QUERY_ROLES

    @classmethod
    def can_manage_users(cls) -> bool:
        return cls.current_role() in USER_ADMIN_ROLES

    @classmethod
    def require_crud(cls) -> None:
        if not cls.can_crud():
            raise AuthorizationError("Tu rol no tiene permisos para operaciones CRUD.")

    @classmethod
    def require_query(cls) -> None:
        if not cls.can_query():
            raise AuthorizationError("Tu rol no tiene permisos para consultas.")

    @classmethod
    def require_manage_users(cls) -> None:
        if not cls.can_manage_users():
            raise AuthorizationError("Solo un administrador puede gestionar usuarios.")
