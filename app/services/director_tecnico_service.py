from __future__ import annotations

from datetime import date

from app.dao.director_tecnico_dao import DirectorTecnicoDAO
from app.services.base_service import BaseService, ValidationError


class DirectorTecnicoService(BaseService):
    def __init__(self, director_tecnico_dao: DirectorTecnicoDAO) -> None:
        self.director_tecnico_dao = director_tecnico_dao

    def listar(self) -> list[dict]:
        self.require_query()
        return self.director_tecnico_dao.listar()

    def crear(self, nombre: str, nacionalidad: str, fecha_nacimiento: date, id_equipo: int) -> int:
        self.require_crud()
        self._validar(nombre, nacionalidad, fecha_nacimiento, id_equipo)
        return self.director_tecnico_dao.crear(
            nombre.strip(),
            nacionalidad.strip(),
            fecha_nacimiento,
            id_equipo,
        )

    def actualizar(
        self,
        id_dt: int,
        nombre: str,
        nacionalidad: str,
        fecha_nacimiento: date,
        id_equipo: int,
    ) -> None:
        self.require_crud()
        self._validar(nombre, nacionalidad, fecha_nacimiento, id_equipo)
        self.director_tecnico_dao.actualizar(
            id_dt,
            nombre.strip(),
            nacionalidad.strip(),
            fecha_nacimiento,
            id_equipo,
        )

    def eliminar(self, id_dt: int) -> None:
        self.require_crud()
        self.director_tecnico_dao.eliminar(id_dt)

    @staticmethod
    def _validar(
        nombre: str,
        nacionalidad: str,
        fecha_nacimiento: date | None,
        id_equipo: int | None,
    ) -> None:
        if not nombre.strip():
            raise ValidationError("El nombre del director técnico es obligatorio.")
        if not nacionalidad.strip():
            raise ValidationError("La nacionalidad es obligatoria.")
        if fecha_nacimiento is None:
            raise ValidationError("La fecha de nacimiento es obligatoria.")
        if id_equipo is None:
            raise ValidationError("Debes seleccionar un equipo.")
