from __future__ import annotations

from app.dao.grupo_dao import GrupoDAO
from app.services.base_service import BaseService, ValidationError


class GrupoService(BaseService):
    def __init__(self, grupo_dao: GrupoDAO) -> None:
        self.grupo_dao = grupo_dao

    def listar(self) -> list[dict]:
        self.require_query()
        return self.grupo_dao.listar()

    def crear(self, nombre_grupo: str) -> int:
        self.require_crud()
        self._validar(nombre_grupo)
        return self.grupo_dao.crear(nombre_grupo.strip().upper())

    def actualizar(self, id_grupo: int, nombre_grupo: str) -> None:
        self.require_crud()
        self._validar(nombre_grupo)
        self.grupo_dao.actualizar(id_grupo, nombre_grupo.strip().upper())

    def eliminar(self, id_grupo: int) -> None:
        self.require_crud()
        self.grupo_dao.eliminar(id_grupo)

    @staticmethod
    def _validar(nombre_grupo: str) -> None:
        value = nombre_grupo.strip().upper()
        if value not in {"A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L"}:
            raise ValidationError("El grupo debe ser una letra entre A y L.")
