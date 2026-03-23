from __future__ import annotations

from app.dao.consulta_dao import ConsultaDAO
from app.services.base_service import BaseService


class ConsultaService(BaseService):
    def __init__(self, consulta_dao: ConsultaDAO) -> None:
        self.consulta_dao = consulta_dao

    def jugador_mas_costoso_por_confederacion(self) -> tuple[list[str], list[tuple]]:
        self.require_query()
        rows = self.consulta_dao.jugador_mas_costoso_por_confederacion()
        return ["Confederación", "Jugador", "Valor mercado"], rows

    def partidos_por_estadio(self, id_estadio: int) -> tuple[list[str], list[tuple]]:
        self.require_query()
        rows = self.consulta_dao.partidos_por_estadio(id_estadio)
        return [
            "ID",
            "Fecha",
            "Estadio",
            "Grupo",
            "Local",
            "Visitante",
            "Goles local",
            "Goles visitante",
        ], rows

    def equipo_mas_costoso_por_pais(self) -> tuple[list[str], list[tuple]]:
        self.require_query()
        rows = self.consulta_dao.equipo_mas_costoso_por_pais()
        return ["País anfitrión", "Equipo", "Valor total"], rows

    def jugadores_menores_21(self) -> tuple[list[str], list[tuple]]:
        self.require_query()
        rows = self.consulta_dao.jugadores_menores_21()
        return ["Equipo", "Cantidad jugadores < 21"], rows
