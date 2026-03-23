from __future__ import annotations

from app.dao.ciudad_dao import CiudadDAO
from app.services.base_service import BaseService, ValidationError


class CiudadService(BaseService):
    def __init__(self, ciudad_dao: CiudadDAO) -> None:
        self.ciudad_dao = ciudad_dao

    def listar(self) -> list[dict]:
        self.require_query()
        return self.ciudad_dao.listar()

    def crear(self, nombre: str, id_pais_anfitrion: int) -> int:
        self.require_crud()
        self._validar(nombre, id_pais_anfitrion)
        return self.ciudad_dao.crear(nombre.strip(), id_pais_anfitrion)

    def actualizar(self, id_ciudad: int, nombre: str, id_pais_anfitrion: int) -> None:
        self.require_crud()
        self._validar(nombre, id_pais_anfitrion)
        self.ciudad_dao.actualizar(id_ciudad, nombre.strip(), id_pais_anfitrion)

    def eliminar(self, id_ciudad: int) -> None:
        self.require_crud()
        self.ciudad_dao.eliminar(id_ciudad)

    @staticmethod
    def _validar(nombre: str, id_pais_anfitrion: int | None) -> None:
        if not nombre.strip():
            raise ValidationError("El nombre de la ciudad es obligatorio.")
        if id_pais_anfitrion is None:
            raise ValidationError("Debes seleccionar un país anfitrión.")
