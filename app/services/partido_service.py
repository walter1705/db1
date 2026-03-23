from __future__ import annotations

from app.dao.partido_dao import PartidoDAO
from app.services.base_service import BaseService, ValidationError


class PartidoService(BaseService):
    def __init__(self, partido_dao: PartidoDAO) -> None:
        self.partido_dao = partido_dao

    def listar(self) -> list[dict]:
        self.require_query()
        return self.partido_dao.listar()

    def crear(
        self,
        fecha_hora,
        id_estadio: int,
        id_grupo: int,
        id_equipo_local: int,
        id_equipo_visitante: int,
        goles_local: int,
        goles_visitante: int,
    ) -> int:
        self.require_crud()
        self._validar(
            fecha_hora,
            id_estadio,
            id_grupo,
            id_equipo_local,
            id_equipo_visitante,
            goles_local,
            goles_visitante,
        )
        return self.partido_dao.crear(
            fecha_hora,
            id_estadio,
            id_grupo,
            id_equipo_local,
            id_equipo_visitante,
            goles_local,
            goles_visitante,
        )

    def actualizar(
        self,
        id_partido: int,
        fecha_hora,
        id_estadio: int,
        id_grupo: int,
        id_equipo_local: int,
        id_equipo_visitante: int,
        goles_local: int,
        goles_visitante: int,
    ) -> None:
        self.require_crud()
        self._validar(
            fecha_hora,
            id_estadio,
            id_grupo,
            id_equipo_local,
            id_equipo_visitante,
            goles_local,
            goles_visitante,
        )
        self.partido_dao.actualizar(
            id_partido,
            fecha_hora,
            id_estadio,
            id_grupo,
            id_equipo_local,
            id_equipo_visitante,
            goles_local,
            goles_visitante,
        )

    def eliminar(self, id_partido: int) -> None:
        self.require_crud()
        self.partido_dao.eliminar(id_partido)

    @staticmethod
    def _validar(
        fecha_hora,
        id_estadio: int | None,
        id_grupo: int | None,
        id_equipo_local: int | None,
        id_equipo_visitante: int | None,
        goles_local: int,
        goles_visitante: int,
    ) -> None:
        if fecha_hora is None:
            raise ValidationError("La fecha y hora del partido es obligatoria.")
        if id_estadio is None:
            raise ValidationError("Debes seleccionar un estadio.")
        if id_grupo is None:
            raise ValidationError("Debes seleccionar un grupo.")
        if id_equipo_local is None or id_equipo_visitante is None:
            raise ValidationError("Debes seleccionar equipos local y visitante.")
        if id_equipo_local == id_equipo_visitante:
            raise ValidationError("El equipo local y visitante deben ser diferentes.")
        if goles_local < 0 or goles_visitante < 0:
            raise ValidationError("Los goles no pueden ser negativos.")
