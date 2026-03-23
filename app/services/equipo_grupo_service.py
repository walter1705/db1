from __future__ import annotations

from app.dao.equipo_grupo_dao import EquipoGrupoDAO
from app.services.base_service import BaseService, ValidationError


class EquipoGrupoService(BaseService):
    def __init__(self, equipo_grupo_dao: EquipoGrupoDAO) -> None:
        self.equipo_grupo_dao = equipo_grupo_dao

    def listar(self) -> list[dict]:
        self.require_query()
        return self.equipo_grupo_dao.listar()

    def crear(self, id_equipo: int, id_grupo: int) -> int:
        self.require_crud()
        self._validar(id_equipo, id_grupo)
        return self.equipo_grupo_dao.crear(id_equipo, id_grupo)

    def actualizar(self, id_equipo_grupo: int, id_equipo: int, id_grupo: int) -> None:
        self.require_crud()
        self._validar(id_equipo, id_grupo)
        self.equipo_grupo_dao.actualizar(id_equipo_grupo, id_equipo, id_grupo)

    def eliminar(self, id_equipo_grupo: int) -> None:
        self.require_crud()
        self.equipo_grupo_dao.eliminar(id_equipo_grupo)

    @staticmethod
    def _validar(id_equipo: int | None, id_grupo: int | None) -> None:
        if id_equipo is None:
            raise ValidationError("Debes seleccionar un equipo.")
        if id_grupo is None:
            raise ValidationError("Debes seleccionar un grupo.")
