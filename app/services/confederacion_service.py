from __future__ import annotations

from app.dao.confederacion_dao import ConfederacionDAO
from app.services.base_service import BaseService, ValidationError


class ConfederacionService(BaseService):
    def __init__(self, confederacion_dao: ConfederacionDAO) -> None:
        self.confederacion_dao = confederacion_dao

    def listar(self) -> list[dict]:
        self.require_query()
        return self.confederacion_dao.listar()

    def crear(self, nombre: str, siglas: str) -> int:
        self.require_crud()
        self._validar(nombre, siglas)
        return self.confederacion_dao.crear(nombre.strip(), siglas.strip().upper())

    def actualizar(self, id_confederacion: int, nombre: str, siglas: str) -> None:
        self.require_crud()
        self._validar(nombre, siglas)
        self.confederacion_dao.actualizar(id_confederacion, nombre.strip(), siglas.strip().upper())

    def eliminar(self, id_confederacion: int) -> None:
        self.require_crud()
        self.confederacion_dao.eliminar(id_confederacion)

    @staticmethod
    def _validar(nombre: str, siglas: str) -> None:
        if not nombre.strip():
            raise ValidationError("El nombre de la confederación es obligatorio.")
        if not siglas.strip():
            raise ValidationError("Las siglas son obligatorias.")
