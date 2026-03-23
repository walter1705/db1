from __future__ import annotations

from app.dao.estadio_dao import EstadioDAO
from app.services.base_service import BaseService, ValidationError


class EstadioService(BaseService):
    def __init__(self, estadio_dao: EstadioDAO) -> None:
        self.estadio_dao = estadio_dao

    def listar(self) -> list[dict]:
        self.require_query()
        return self.estadio_dao.listar()

    def crear(self, nombre: str, capacidad: int, id_ciudad: int) -> int:
        self.require_crud()
        self._validar(nombre, capacidad, id_ciudad)
        return self.estadio_dao.crear(nombre.strip(), capacidad, id_ciudad)

    def actualizar(self, id_estadio: int, nombre: str, capacidad: int, id_ciudad: int) -> None:
        self.require_crud()
        self._validar(nombre, capacidad, id_ciudad)
        self.estadio_dao.actualizar(id_estadio, nombre.strip(), capacidad, id_ciudad)

    def eliminar(self, id_estadio: int) -> None:
        self.require_crud()
        self.estadio_dao.eliminar(id_estadio)

    @staticmethod
    def _validar(nombre: str, capacidad: int, id_ciudad: int | None) -> None:
        if not nombre.strip():
            raise ValidationError("El nombre del estadio es obligatorio.")
        if capacidad <= 0:
            raise ValidationError("La capacidad del estadio debe ser mayor a 0.")
        if id_ciudad is None:
            raise ValidationError("Debes seleccionar una ciudad.")
