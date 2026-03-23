from __future__ import annotations

from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDoubleSpinBox,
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
)

from app.services.base_service import AuthorizationError, ValidationError
from app.services.catalogo_service import CatalogoService
from app.services.jugador_service import JugadorService


class JugadoresWidget(QWidget):
    def __init__(self, jugador_service: JugadorService, catalogo_service: CatalogoService) -> None:
        super().__init__()
        self.jugador_service = jugador_service
        self.catalogo_service = catalogo_service
        self.jugador_seleccionado_id: int | None = None
        self._records: list[dict] = []

        self.role_label = QLabel("")
        self.filter_equipo_combo = QComboBox()
        self.table = QTableWidget(0, 8)

        self.nombre_input = QLineEdit()
        self.fecha_input = QDateEdit()
        self.fecha_input.setCalendarPopup(True)
        self.fecha_input.setDate(QDate(2000, 1, 1))
        self.posicion_input = QLineEdit()
        self.peso_input = QDoubleSpinBox()
        self.peso_input.setRange(1, 199.99)
        self.peso_input.setDecimals(2)
        self.estatura_input = QDoubleSpinBox()
        self.estatura_input.setRange(0.3, 2.49)
        self.estatura_input.setDecimals(2)
        self.valor_input = QDoubleSpinBox()
        self.valor_input.setRange(0, 999_999_999.99)
        self.valor_input.setDecimals(2)
        self.equipo_combo = QComboBox()

        self.btn_new = QPushButton("Nuevo")
        self.btn_save = QPushButton("Guardar")
        self.btn_delete = QPushButton("Eliminar")

        self._build_ui()
        self._load_catalogs()
        self._load_jugadores()
        self._apply_permissions()

    def _build_ui(self) -> None:
        self.table.setHorizontalHeaderLabels(
            ["ID", "Jugador", "Equipo", "Edad", "Posición", "Peso", "Estatura", "Valor mercado"]
        )
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.itemSelectionChanged.connect(self._on_row_selected)
        self.table.horizontalHeader().setStretchLastSection(True)

        filter_layout = QHBoxLayout()
        filter_layout.addWidget(QLabel("Filtrar por equipo"))
        filter_layout.addWidget(self.filter_equipo_combo)
        filter_layout.addStretch()

        self.filter_equipo_combo.currentIndexChanged.connect(self._load_jugadores)

        form_box = QGroupBox("Gestión de jugadores")
        form_layout = QFormLayout()
        form_layout.addRow("Nombre", self.nombre_input)
        form_layout.addRow("Fecha nacimiento", self.fecha_input)
        form_layout.addRow("Posición", self.posicion_input)
        form_layout.addRow("Peso", self.peso_input)
        form_layout.addRow("Estatura", self.estatura_input)
        form_layout.addRow("Valor mercado", self.valor_input)
        form_layout.addRow("Equipo", self.equipo_combo)
        form_box.setLayout(form_layout)

        self.btn_new.clicked.connect(self._clear_form)
        self.btn_save.clicked.connect(self._save)
        self.btn_delete.clicked.connect(self._delete)

        actions = QHBoxLayout()
        actions.addWidget(self.btn_new)
        actions.addStretch()
        actions.addWidget(self.btn_delete)
        actions.addWidget(self.btn_save)

        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.addWidget(QLabel("CRUD de jugadores por equipo"))
        layout.addWidget(self.role_label)
        layout.addLayout(filter_layout)
        layout.addWidget(self.table)
        layout.addWidget(form_box)
        layout.addLayout(actions)
        self.setLayout(layout)

    def _load_catalogs(self) -> None:
        equipos = self.catalogo_service.equipos()

        self.filter_equipo_combo.blockSignals(True)
        self.filter_equipo_combo.clear()
        self.filter_equipo_combo.addItem("Todos", None)
        for id_equipo, nombre in equipos:
            self.filter_equipo_combo.addItem(nombre, id_equipo)
        self.filter_equipo_combo.blockSignals(False)

        self.equipo_combo.clear()
        for id_equipo, nombre in equipos:
            self.equipo_combo.addItem(nombre, id_equipo)

    def _load_jugadores(self) -> None:
        id_equipo = self.filter_equipo_combo.currentData()
        self._records = self.jugador_service.listar(id_equipo=id_equipo)

        self.table.setRowCount(len(self._records))
        for row_idx, rec in enumerate(self._records):
            values = [
                rec["id_jugador"],
                rec["nombre"],
                rec["equipo"],
                rec["edad"],
                rec["posicion"],
                f"{rec['peso']:.2f}",
                f"{rec['estatura']:.2f}",
                f"{rec['valor_mercado']:.2f}",
            ]
            for col_idx, value in enumerate(values):
                item = QTableWidgetItem(str(value))
                if col_idx == 0:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row_idx, col_idx, item)
        self.table.resizeColumnsToContents()

    def _on_row_selected(self) -> None:
        selected = self.table.selectedItems()
        if not selected:
            return

        row = selected[0].row()
        self.jugador_seleccionado_id = int(self.table.item(row, 0).text())
        nombre = self.table.item(row, 1).text()
        equipo = self.table.item(row, 2).text()
        posicion = self.table.item(row, 4).text()
        peso = float(self.table.item(row, 5).text())
        estatura = float(self.table.item(row, 6).text())
        valor = float(self.table.item(row, 7).text())

        full_record = next((r for r in self._records if r["id_jugador"] == self.jugador_seleccionado_id), None)
        if full_record is None:
            return

        self.nombre_input.setText(nombre)
        fecha = full_record["fecha_nacimiento"]
        self.fecha_input.setDate(QDate(fecha.year, fecha.month, fecha.day))
        self.posicion_input.setText(posicion)
        self.peso_input.setValue(peso)
        self.estatura_input.setValue(estatura)
        self.valor_input.setValue(valor)
        idx = self.equipo_combo.findText(equipo)
        if idx >= 0:
            self.equipo_combo.setCurrentIndex(idx)

    def _save(self) -> None:
        try:
            payload = {
                "nombre": self.nombre_input.text().strip(),
                "fecha_nacimiento": self.fecha_input.date().toPython(),
                "posicion": self.posicion_input.text().strip(),
                "peso": float(self.peso_input.value()),
                "estatura": float(self.estatura_input.value()),
                "valor_mercado": float(self.valor_input.value()),
                "id_equipo": self.equipo_combo.currentData(),
            }
            if self.jugador_seleccionado_id is None:
                self.jugador_service.crear(**payload)
            else:
                self.jugador_service.actualizar(self.jugador_seleccionado_id, **payload)
        except (AuthorizationError, ValidationError, ValueError) as exc:
            QMessageBox.warning(self, "Jugadores", str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, "Jugadores", f"No fue posible guardar.\n{exc}")
            return

        self._load_jugadores()
        self._clear_form()

    def _delete(self) -> None:
        if self.jugador_seleccionado_id is None:
            QMessageBox.information(self, "Jugadores", "Selecciona un jugador para eliminar.")
            return
        try:
            self.jugador_service.eliminar(self.jugador_seleccionado_id)
        except (AuthorizationError, ValidationError) as exc:
            QMessageBox.warning(self, "Jugadores", str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, "Jugadores", f"No fue posible eliminar.\n{exc}")
            return

        self._load_jugadores()
        self._clear_form()

    def _clear_form(self) -> None:
        self.jugador_seleccionado_id = None
        self.table.clearSelection()
        self.nombre_input.clear()
        self.fecha_input.setDate(QDate(2000, 1, 1))
        self.posicion_input.clear()
        self.peso_input.setValue(1.0)
        self.estatura_input.setValue(0.3)
        self.valor_input.setValue(0.0)
        self.equipo_combo.setCurrentIndex(0)

    def _apply_permissions(self) -> None:
        can_edit = self.jugador_service.can_crud()
        self.role_label.setText(
            "Permisos: CRUD habilitado" if can_edit else "Permisos: solo lectura"
        )
        self.role_label.setStyleSheet(
            "color: #2C687B;" if can_edit else "color: #DB1A1A;"
        )
        for widget in [
            self.nombre_input,
            self.fecha_input,
            self.posicion_input,
            self.peso_input,
            self.estatura_input,
            self.valor_input,
            self.equipo_combo,
        ]:
            widget.setEnabled(can_edit)
        self.btn_new.setEnabled(can_edit)
        self.btn_save.setEnabled(can_edit)
        self.btn_delete.setEnabled(can_edit)
