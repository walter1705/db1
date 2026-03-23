from __future__ import annotations

from app.dao.equipo_dao import EquipoDAO
from app.models.equipo import Equipo
from app.services.base_service import BaseService, ValidationError


class EquipoService(BaseService):
    def __init__(self, equipo_dao: EquipoDAO) -> None:
        self.equipo_dao = equipo_dao

    def listar_equipos(self) -> list[Equipo]:
        self.require_query()
        return self.equipo_dao.listar()

    def listar_confederaciones(self) -> list[tuple[int, str]]:
        self.require_query()
        return self.equipo_dao.listar_confederaciones()

    def crear_equipo(self, nombre: str, pais: str, id_confederacion: int) -> int:
        self.require_crud()
        self._validar_datos(nombre, pais, id_confederacion)
        return self.equipo_dao.crear(nombre.strip(), pais.strip(), id_confederacion)

    def actualizar_equipo(self, id_equipo: int, nombre: str, pais: str, id_confederacion: int) -> None:
        self.require_crud()
        self._validar_datos(nombre, pais, id_confederacion)
        self.equipo_dao.actualizar(id_equipo, nombre.strip(), pais.strip(), id_confederacion)

    def eliminar_equipo(self, id_equipo: int) -> None:
        self.require_crud()
        self.equipo_dao.eliminar(id_equipo)

    @staticmethod
    def _validar_datos(nombre: str, pais: str, id_confederacion: int | None) -> None:
        if not nombre.strip():
            raise ValidationError("El nombre del equipo es obligatorio.")

        if not pais.strip():
            raise ValidationError("El país del equipo es obligatorio.")

        if id_confederacion is None:
            raise ValidationError("Debes seleccionar una confederación.")
