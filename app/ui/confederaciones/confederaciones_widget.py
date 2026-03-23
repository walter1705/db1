from __future__ import annotations

from app.services.confederacion_service import ConfederacionService
from app.ui.common.crud_widget import CrudWidget, FieldSpec


class ConfederacionesWidget(CrudWidget):
    def __init__(self, confederacion_service: ConfederacionService) -> None:
        self.confederacion_service = confederacion_service

        super().__init__(
            title="Gestión de confederaciones",
            columns=[
                ("id_confederacion", "ID"),
                ("nombre", "Nombre"),
                ("siglas", "Siglas"),
            ],
            fields=[
                FieldSpec("nombre", "Nombre", required=True),
                FieldSpec("siglas", "Siglas", required=True),
            ],
            id_field="id_confederacion",
            list_callback=self.confederacion_service.listar,
            create_callback=lambda payload: self.confederacion_service.crear(
                payload["nombre"], payload["siglas"]
            ),
            update_callback=lambda row_id, payload: self.confederacion_service.actualizar(
                row_id, payload["nombre"], payload["siglas"]
            ),
            delete_callback=self.confederacion_service.eliminar,
            can_edit_callback=self.confederacion_service.can_crud,
        )
