from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
    QComboBox,
)

from app.models.equipo import Equipo
from app.services.base_service import AuthorizationError, ValidationError
from app.services.equipo_service import EquipoService
from app.utils.session import Session


class EquiposWidget(QWidget):
    def __init__(self, equipo_service: EquipoService) -> None:
        super().__init__()
        self.equipo_service = equipo_service
        self.equipo_seleccionado_id: int | None = None

        self.table = QTableWidget(0, 5)
        self.nombre_input = QLineEdit()
        self.pais_input = QLineEdit()
        self.confederacion_combo = QComboBox()
        self.guardar_button = QPushButton("Guardar")
        self.nuevo_button = QPushButton("Nuevo")
        self.eliminar_button = QPushButton("Eliminar")
        self.rol_label = QLabel()

        self._build_ui()
        self._load_confederaciones()
        self._load_equipos()
        self._apply_permissions()

    def _build_ui(self) -> None:
        self.table.setHorizontalHeaderLabels(
            ["ID", "Equipo", "País", "Confederación", "Valor total"]
        )
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.itemSelectionChanged.connect(self._on_table_selection_changed)
        self.table.horizontalHeader().setStretchLastSection(True)

        form_box = QGroupBox("Gestión de equipos")
        form_layout = QFormLayout()
        form_layout.addRow("Nombre", self.nombre_input)
        form_layout.addRow("País", self.pais_input)
        form_layout.addRow("Confederación", self.confederacion_combo)
        form_box.setLayout(form_layout)

        self.guardar_button.clicked.connect(self._guardar)
        self.nuevo_button.clicked.connect(self._limpiar_formulario)
        self.eliminar_button.clicked.connect(self._eliminar)

        actions = QHBoxLayout()
        actions.addWidget(self.nuevo_button)
        actions.addStretch()
        actions.addWidget(self.eliminar_button)
        actions.addWidget(self.guardar_button)

        layout = QVBoxLayout()
        layout.setSpacing(12)
        layout.addWidget(QLabel("CRUD inicial de equipos"))
        layout.addWidget(self.rol_label)
        layout.addWidget(self.table)
        layout.addWidget(form_box)
        layout.addLayout(actions)
        self.setLayout(layout)

    def _apply_permissions(self) -> None:
        role = Session.user.tipo_usuario if Session.user else "Sin sesión"
        can_edit = role in {"Administrador", "Tradicional"}

        self.rol_label.setText(
            "Permisos: CRUD habilitado" if can_edit else "Permisos: solo lectura"
        )
        self.rol_label.setStyleSheet(
            "color: #2C687B;" if can_edit else "color: #DB1A1A;"
        )

        self.nombre_input.setEnabled(can_edit)
        self.pais_input.setEnabled(can_edit)
        self.confederacion_combo.setEnabled(can_edit)
        self.guardar_button.setEnabled(can_edit)
        self.nuevo_button.setEnabled(can_edit)
        self.eliminar_button.setEnabled(can_edit)

    def _load_confederaciones(self) -> None:
        self.confederacion_combo.clear()
        for id_confederacion, nombre in self.equipo_service.listar_confederaciones():
            self.confederacion_combo.addItem(nombre, id_confederacion)

    def _load_equipos(self) -> None:
        equipos = self.equipo_service.listar_equipos()
        self.table.setRowCount(len(equipos))

        for row_index, equipo in enumerate(equipos):
            self._set_row(row_index, equipo)

        self.table.resizeColumnsToContents()

    def _set_row(self, row_index: int, equipo: Equipo) -> None:
        values = [
            str(equipo.id_equipo),
            equipo.nombre,
            equipo.pais,
            equipo.nombre_confederacion,
            f"{equipo.valor_total_equipo:,.2f}",
        ]

        for column_index, value in enumerate(values):
            item = QTableWidgetItem(value)
            if column_index == 0:
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row_index, column_index, item)

    def _on_table_selection_changed(self) -> None:
        selected_items = self.table.selectedItems()
        if not selected_items:
            return

        row = selected_items[0].row()
        self.equipo_seleccionado_id = int(self.table.item(row, 0).text())
        self.nombre_input.setText(self.table.item(row, 1).text())
        self.pais_input.setText(self.table.item(row, 2).text())

        confederacion = self.table.item(row, 3).text()
        index = self.confederacion_combo.findText(confederacion)
        if index >= 0:
            self.confederacion_combo.setCurrentIndex(index)

    def _guardar(self) -> None:
        nombre = self.nombre_input.text()
        pais = self.pais_input.text()
        id_confederacion = self.confederacion_combo.currentData()

        try:
            if self.equipo_seleccionado_id is None:
                self.equipo_service.crear_equipo(nombre, pais, id_confederacion)
            else:
                self.equipo_service.actualizar_equipo(
                    self.equipo_seleccionado_id,
                    nombre,
                    pais,
                    id_confederacion,
                )
        except (AuthorizationError, ValidationError, ValueError) as exc:
            QMessageBox.warning(self, "Equipos", str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, "Equipos", f"No fue posible guardar el equipo.\n{exc}")
            return

        self._reload_state()

    def _eliminar(self) -> None:
        if self.equipo_seleccionado_id is None:
            QMessageBox.information(self, "Equipos", "Selecciona un equipo para eliminar.")
            return

        try:
            self.equipo_service.eliminar_equipo(self.equipo_seleccionado_id)
        except AuthorizationError as exc:
            QMessageBox.warning(self, "Equipos", str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, "Equipos", f"No fue posible eliminar el equipo.\n{exc}")
            return

        self._reload_state()

    def _reload_state(self) -> None:
        self._limpiar_formulario()
        self._load_equipos()

    def _limpiar_formulario(self) -> None:
        self.equipo_seleccionado_id = None
        self.nombre_input.clear()
        self.pais_input.clear()
        self.confederacion_combo.setCurrentIndex(0)
        self.table.clearSelection()
