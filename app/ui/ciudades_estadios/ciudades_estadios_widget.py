from __future__ import annotations

from PySide6.QtWidgets import QHBoxLayout, QWidget

from app.services.catalogo_service import CatalogoService
from app.services.ciudad_service import CiudadService
from app.services.estadio_service import EstadioService
from app.ui.common.crud_widget import CrudWidget, FieldSpec


class CiudadesEstadiosWidget(QWidget):
    def __init__(
        self,
        ciudad_service: CiudadService,
        estadio_service: EstadioService,
        catalogo_service: CatalogoService,
    ) -> None:
        super().__init__()
        self.ciudad_service = ciudad_service
        self.estadio_service = estadio_service
        self.catalogo_service = catalogo_service

        self.ciudad_widget = CrudWidget(
            title="Gestión de ciudades",
            columns=[
                ("id_ciudad", "ID"),
                ("nombre", "Ciudad"),
                ("pais_anfitrion", "País anfitrión"),
            ],
            fields=[
                FieldSpec("nombre", "Nombre", required=True),
                FieldSpec(
                    "id_pais_anfitrion",
                    "País anfitrión",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.paises_anfitrion,
                ),
            ],
            id_field="id_ciudad",
            list_callback=self.ciudad_service.listar,
            create_callback=self._crear_ciudad,
            update_callback=self._actualizar_ciudad,
            delete_callback=self._eliminar_ciudad,
            can_edit_callback=self.ciudad_service.can_crud,
        )

        self.estadio_widget = CrudWidget(
            title="Gestión de estadios",
            columns=[
                ("id_estadio", "ID"),
                ("nombre", "Estadio"),
                ("capacidad", "Capacidad"),
                ("ciudad", "Ciudad"),
                ("pais_anfitrion", "País anfitrión"),
            ],
            fields=[
                FieldSpec("nombre", "Nombre", required=True),
                FieldSpec("capacidad", "Capacidad", field_type="int", required=True, min_int=1),
                FieldSpec(
                    "id_ciudad",
                    "Ciudad",
                    field_type="combo",
                    required=True,
                    options_provider=self.catalogo_service.ciudades,
                ),
            ],
            id_field="id_estadio",
            list_callback=self.estadio_service.listar,
            create_callback=lambda payload: self.estadio_service.crear(
                payload["nombre"],
                payload["capacidad"],
                payload["id_ciudad"],
            ),
            update_callback=lambda row_id, payload: self.estadio_service.actualizar(
                row_id,
                payload["nombre"],
                payload["capacidad"],
                payload["id_ciudad"],
            ),
            delete_callback=self.estadio_service.eliminar,
            can_edit_callback=self.estadio_service.can_crud,
        )

        layout = QHBoxLayout()
        layout.addWidget(self.ciudad_widget, 1)
        layout.addWidget(self.estadio_widget, 1)
        self.setLayout(layout)

    def _crear_ciudad(self, payload: dict) -> int:
        row_id = self.ciudad_service.crear(payload["nombre"], payload["id_pais_anfitrion"])
        self.estadio_widget.reload_data()
        return row_id

    def _actualizar_ciudad(self, row_id: int, payload: dict) -> None:
        self.ciudad_service.actualizar(row_id, payload["nombre"], payload["id_pais_anfitrion"])
        self.estadio_widget.reload_data()

    def _eliminar_ciudad(self, row_id: int) -> None:
        self.ciudad_service.eliminar(row_id)
        self.estadio_widget.reload_data()
