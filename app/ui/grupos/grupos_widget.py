from __future__ import annotations

from PySide6.QtWidgets import QHBoxLayout, QWidget

from app.services.catalogo_service import CatalogoService
from app.services.equipo_grupo_service import EquipoGrupoService
from app.services.grupo_service import GrupoService
from app.ui.common.crud_widget import CrudWidget, FieldSpec


class GruposWidget(QWidget):
    def __init__(
        self,
        grupo_service: GrupoService,
        equipo_grupo_service: EquipoGrupoService,
        catalogo_service: CatalogoService,
    ) -> None:
        super().__init__()
        self.grupo_service = grupo_service
        self.equipo_grupo_service = equipo_grupo_service
        self.catalogo_service = catalogo_service

        self.grupo_widget = CrudWidget(
            title="Gestión de grupos",
            columns=[
                ("id_grupo", "ID"),
                ("nombre_grupo", "Grupo"),
            ],
            fields=[FieldSpec("nombre_grupo", "Grupo (A-L)", required=True)],
            id_field="id_grupo",
            list_callback=self.grupo_service.listar,
            create_callback=lambda payload: self.grupo_service.crear(payload["nombre_grupo"]),
            update_callback=lambda row_id, payload: self.grupo_service.actualizar(
                row_id, payload["nombre_grupo"]
            ),
            delete_callback=self.grupo_service.eliminar,
            can_edit_callback=self.grupo_service.can_crud,
        )

        self.equipo_grupo_widget = CrudWidget(
            title="Asignación de equipos a grupos",
            columns=[
                ("id_equipo_grupo", "ID"),
                ("equipo", "Equipo"),
                ("grupo", "Grupo"),
            ],
            fields=[
                FieldSpec(
                    "id_equipo",
                    "Equipo",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.equipos,
                ),
                FieldSpec(
                    "id_grupo",
                    "Grupo",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.grupos,
                ),
            ],
            id_field="id_equipo_grupo",
            list_callback=self.equipo_grupo_service.listar,
            create_callback=lambda payload: self.equipo_grupo_service.crear(
                payload["id_equipo"], payload["id_grupo"]
            ),
            update_callback=lambda row_id, payload: self.equipo_grupo_service.actualizar(
                row_id, payload["id_equipo"], payload["id_grupo"]
            ),
            delete_callback=self.equipo_grupo_service.eliminar,
            can_edit_callback=self.equipo_grupo_service.can_crud,
        )

        layout = QHBoxLayout()
        layout.addWidget(self.grupo_widget, 1)
        layout.addWidget(self.equipo_grupo_widget, 1)
        self.setLayout(layout)
