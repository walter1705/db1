from __future__ import annotations

from datetime import date

from app.dao.reporte_dao import ReporteDAO
from app.models.reporte import ReportTable
from app.services.base_service import BaseService


class ReporteService(BaseService):
    def __init__(self, reporte_dao: ReporteDAO) -> None:
        self.reporte_dao = reporte_dao

    def reporte_bitacora(self, desde: date, hasta: date) -> ReportTable:
        self.require_query()
        rows = self.reporte_dao.bitacora_por_rango(desde, hasta)
        return ReportTable(
            titulo="Bitácora de accesos",
            columnas=["ID", "Usuario", "Rol", "Ingreso", "Salida"],
            filas=rows,
            filtros={"Desde": str(desde), "Hasta": str(hasta)},
        )

    def reporte_jugadores_filtrados(
        self,
        peso_min: float | None,
        peso_max: float | None,
        estatura_min: float | None,
        estatura_max: float | None,
        id_equipo: int | None,
        equipo_texto: str,
    ) -> ReportTable:
        self.require_query()
        rows = self.reporte_dao.jugadores_filtrados(
            peso_min,
            peso_max,
            estatura_min,
            estatura_max,
            id_equipo,
        )
        return ReportTable(
            titulo="Jugadores filtrados",
            columnas=["Jugador", "Equipo", "Posición", "Peso", "Estatura", "Valor mercado"],
            filas=rows,
            filtros={
                "Peso min": "-" if peso_min is None else str(peso_min),
                "Peso max": "-" if peso_max is None else str(peso_max),
                "Estatura min": "-" if estatura_min is None else str(estatura_min),
                "Estatura max": "-" if estatura_max is None else str(estatura_max),
                "Equipo": equipo_texto or "Todos",
            },
        )

    def reporte_valor_equipos(self) -> ReportTable:
        self.require_query()
        rows = self.reporte_dao.valor_equipos_por_confederacion()
        return ReportTable(
            titulo="Valor de jugadores por equipo y confederación",
            columnas=["Confederación", "Equipo", "Valor total jugadores"],
            filas=rows,
            filtros={},
        )

    def reporte_equipos_por_pais(self) -> ReportTable:
        self.require_query()
        rows = self.reporte_dao.equipos_por_pais_anfitrion()
        return ReportTable(
            titulo="Equipos por país anfitrión",
            columnas=["País anfitrión", "Equipo"],
            filas=rows,
            filtros={},
        )
