from __future__ import annotations

from app.services.catalogo_service import CatalogoService
from app.services.director_tecnico_service import DirectorTecnicoService
from app.ui.common.crud_widget import CrudWidget, FieldSpec


class DirectoresWidget(CrudWidget):
    def __init__(
        self,
        director_tecnico_service: DirectorTecnicoService,
        catalogo_service: CatalogoService,
    ) -> None:
        self.director_tecnico_service = director_tecnico_service
        self.catalogo_service = catalogo_service

        super().__init__(
            title="Gestión de directores técnicos",
            columns=[
                ("id_dt", "ID"),
                ("nombre", "Nombre"),
                ("nacionalidad", "Nacionalidad"),
                ("fecha_nacimiento", "Fecha nacimiento"),
                ("equipo", "Equipo"),
            ],
            fields=[
                FieldSpec("nombre", "Nombre", required=True),
                FieldSpec("nacionalidad", "Nacionalidad", required=True),
                FieldSpec("fecha_nacimiento", "Fecha nacimiento", field_type="date", required=True),
                FieldSpec(
                    "id_equipo",
                    "Equipo",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.equipos,
                ),
            ],
            id_field="id_dt",
            list_callback=self.director_tecnico_service.listar,
            create_callback=lambda payload: self.director_tecnico_service.crear(
                payload["nombre"],
                payload["nacionalidad"],
                payload["fecha_nacimiento"],
                payload["id_equipo"],
            ),
            update_callback=lambda row_id, payload: self.director_tecnico_service.actualizar(
                row_id,
                payload["nombre"],
                payload["nacionalidad"],
                payload["fecha_nacimiento"],
                payload["id_equipo"],
            ),
            delete_callback=self.director_tecnico_service.eliminar,
            can_edit_callback=self.director_tecnico_service.can_crud,
        )
