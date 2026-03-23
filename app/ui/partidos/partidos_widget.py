from __future__ import annotations

from app.services.catalogo_service import CatalogoService
from app.services.partido_service import PartidoService
from app.ui.common.crud_widget import CrudWidget, FieldSpec


class PartidosWidget(CrudWidget):
    def __init__(self, partido_service: PartidoService, catalogo_service: CatalogoService) -> None:
        self.partido_service = partido_service
        self.catalogo_service = catalogo_service

        super().__init__(
            title="Gestión de partidos",
            columns=[
                ("id_partido", "ID"),
                ("fecha_hora", "Fecha y hora"),
                ("estadio", "Estadio"),
                ("grupo", "Grupo"),
                ("equipo_local", "Local"),
                ("equipo_visitante", "Visitante"),
                ("goles_local", "Goles L"),
                ("goles_visitante", "Goles V"),
            ],
            fields=[
                FieldSpec("fecha_hora", "Fecha y hora", field_type="datetime", required=True),
                FieldSpec(
                    "id_estadio",
                    "Estadio",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.estadios,
                ),
                FieldSpec(
                    "id_grupo",
                    "Grupo",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.grupos,
                ),
                FieldSpec(
                    "id_equipo_local",
                    "Equipo local",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.equipos,
                ),
                FieldSpec(
                    "id_equipo_visitante",
                    "Equipo visitante",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.equipos,
                ),
                FieldSpec("goles_local", "Goles local", field_type="int", required=True, min_int=0),
                FieldSpec("goles_visitante", "Goles visitante", field_type="int", required=True, min_int=0),
            ],
            id_field="id_partido",
            list_callback=self.partido_service.listar,
            create_callback=lambda payload: self.partido_service.crear(**payload),
            update_callback=lambda row_id, payload: self.partido_service.actualizar(row_id, **payload),
            delete_callback=self.partido_service.eliminar,
            can_edit_callback=self.partido_service.can_crud,
        )
