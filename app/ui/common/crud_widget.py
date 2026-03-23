from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, datetime

from PySide6.QtCore import QDate, QDateTime, Qt
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDateTimeEdit,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QDoubleSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.services.base_service import AuthorizationError, ServiceError


@dataclass(slots=True)
class FieldSpec:
    name: str
    label: str
    field_type: str = "text"  # text, int, float, date, datetime, combo, password
    required: bool = False
    options_provider: Callable[[], list[tuple[int, str]]] | None = None
    min_int: int = 0
    max_int: int = 2_000_000_000
    decimals: int = 2
    min_float: float = 0.0
    max_float: float = 1_000_000_000.0


class CrudWidget(QWidget):
    def __init__(
        self,
        title: str,
        columns: list[tuple[str, str]],
        fields: list[FieldSpec],
        id_field: str,
        list_callback: Callable[[], list[dict]],
        create_callback: Callable[[dict], int],
        update_callback: Callable[[int, dict], None],
        delete_callback: Callable[[int], None],
        can_edit_callback: Callable[[], bool],
    ) -> None:
        super().__init__()
        self.title = title
        self.columns = columns
        self.fields = fields
        self.id_field = id_field
        self.list_callback = list_callback
        self.create_callback = create_callback
        self.update_callback = update_callback
        self.delete_callback = delete_callback
        self.can_edit_callback = can_edit_callback

        self._records: list[dict] = []
        self._selected_id: int | None = None
        self._inputs: dict[str, QWidget] = {}

        self.table = QTableWidget(0, len(self.columns))
        self.role_label = QLabel("")
        self.btn_new = QPushButton("Nuevo")
        self.btn_save = QPushButton("Guardar")
        self.btn_delete = QPushButton("Eliminar")

        self._build_ui()
        self.reload_data()
        self._apply_permissions()

    def _build_ui(self) -> None:
        self.table.setHorizontalHeaderLabels([label for _, label in self.columns])
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.itemSelectionChanged.connect(self._on_row_selected)
        self.table.horizontalHeader().setStretchLastSection(True)

        form_box = QGroupBox(self.title)
        form_layout = QFormLayout()
        for spec in self.fields:
            widget = self._build_input_for_spec(spec)
            self._inputs[spec.name] = widget
            form_layout.addRow(spec.label, widget)
        form_box.setLayout(form_layout)

        self.btn_new.clicked.connect(self.clear_form)
        self.btn_save.clicked.connect(self._on_save)
        self.btn_delete.clicked.connect(self._on_delete)

        actions = QHBoxLayout()
        actions.addWidget(self.btn_new)
        actions.addStretch()
        actions.addWidget(self.btn_delete)
        actions.addWidget(self.btn_save)

        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.addWidget(QLabel(self.title))
        layout.addWidget(self.role_label)
        layout.addWidget(self.table)
        layout.addWidget(form_box)
        layout.addLayout(actions)
        self.setLayout(layout)

    def _build_input_for_spec(self, spec: FieldSpec) -> QWidget:
        if spec.field_type == "combo":
            combo = QComboBox()
            return combo
        if spec.field_type == "int":
            spin = QSpinBox()
            spin.setRange(spec.min_int, spec.max_int)
            return spin
        if spec.field_type == "float":
            spin = QDoubleSpinBox()
            spin.setDecimals(spec.decimals)
            spin.setRange(spec.min_float, spec.max_float)
            return spin
        if spec.field_type == "date":
            date_edit = QDateEdit()
            date_edit.setCalendarPopup(True)
            date_edit.setDate(QDate.currentDate())
            return date_edit
        if spec.field_type == "datetime":
            dt_edit = QDateTimeEdit()
            dt_edit.setCalendarPopup(True)
            dt_edit.setDateTime(QDateTime.currentDateTime())
            dt_edit.setDisplayFormat("yyyy-MM-dd HH:mm:ss")
            return dt_edit

        line = QLineEdit()
        if spec.field_type == "password":
            line.setEchoMode(QLineEdit.EchoMode.Password)
        return line

    def reload_data(self) -> None:
        self._reload_combo_options()
        self._records = self.list_callback()
        self.table.setRowCount(len(self._records))
        for row_idx, record in enumerate(self._records):
            for col_idx, (key, _) in enumerate(self.columns):
                value = record.get(key)
                if isinstance(value, datetime):
                    text = value.strftime("%Y-%m-%d %H:%M:%S")
                elif isinstance(value, date):
                    text = value.strftime("%Y-%m-%d")
                else:
                    text = "" if value is None else str(value)
                item = QTableWidgetItem(text)
                if col_idx == 0:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row_idx, col_idx, item)
        self.table.resizeColumnsToContents()

    def _reload_combo_options(self) -> None:
        for spec in self.fields:
            if spec.field_type != "combo":
                continue
            combo = self._inputs[spec.name]
            assert isinstance(combo, QComboBox)
            previous_value = combo.currentData()
            combo.clear()
            if spec.options_provider is None:
                continue
            for option_id, option_label in spec.options_provider():
                combo.addItem(option_label, option_id)
            if previous_value is not None:
                idx = combo.findData(previous_value)
                if idx >= 0:
                    combo.setCurrentIndex(idx)

    def _on_row_selected(self) -> None:
        selected_items = self.table.selectedItems()
        if not selected_items:
            return
        row = selected_items[0].row()
        if row < 0 or row >= len(self._records):
            return
        record = self._records[row]
        self._selected_id = int(record[self.id_field])

        for spec in self.fields:
            value = record.get(spec.name)
            widget = self._inputs[spec.name]
            if isinstance(widget, QLineEdit):
                widget.setText("" if value is None else str(value))
            elif isinstance(widget, QSpinBox):
                widget.setValue(int(value or 0))
            elif isinstance(widget, QDoubleSpinBox):
                widget.setValue(float(value or 0))
            elif isinstance(widget, QDateEdit):
                if isinstance(value, datetime):
                    widget.setDate(QDate(value.year, value.month, value.day))
                elif isinstance(value, date):
                    widget.setDate(QDate(value.year, value.month, value.day))
            elif isinstance(widget, QDateTimeEdit):
                if isinstance(value, datetime):
                    widget.setDateTime(QDateTime(value))
            elif isinstance(widget, QComboBox):
                idx = widget.findData(value)
                if idx >= 0:
                    widget.setCurrentIndex(idx)

    def _on_save(self) -> None:
        payload = self._collect_payload()

        try:
            if self._selected_id is None:
                self.create_callback(payload)
            else:
                self.update_callback(self._selected_id, payload)
        except (ValueError, ServiceError, AuthorizationError) as exc:
            QMessageBox.warning(self, self.title, str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, self.title, f"No fue posible guardar.\n{exc}")
            return

        self.reload_data()
        self.clear_form()

    def _on_delete(self) -> None:
        if self._selected_id is None:
            QMessageBox.information(self, self.title, "Selecciona un registro para eliminar.")
            return
        try:
            self.delete_callback(self._selected_id)
        except (ServiceError, AuthorizationError) as exc:
            QMessageBox.warning(self, self.title, str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, self.title, f"No fue posible eliminar.\n{exc}")
            return

        self.reload_data()
        self.clear_form()

    def _collect_payload(self) -> dict:
        payload: dict = {}
        for spec in self.fields:
            widget = self._inputs[spec.name]
            value = self._extract_value(widget, spec.field_type)
            if spec.required and (value is None or str(value).strip() == ""):
                raise ValueError(f"El campo '{spec.label}' es obligatorio.")
            payload[spec.name] = value
        return payload

    @staticmethod
    def _extract_value(widget: QWidget, field_type: str):
        if isinstance(widget, QLineEdit):
            return widget.text().strip()
        if isinstance(widget, QSpinBox):
            return widget.value()
        if isinstance(widget, QDoubleSpinBox):
            return float(widget.value())
        if isinstance(widget, QDateEdit):
            return widget.date().toPython()
        if isinstance(widget, QDateTimeEdit):
            return widget.dateTime().toPython()
        if isinstance(widget, QComboBox):
            return widget.currentData()
        return None

    def clear_form(self) -> None:
        self._selected_id = None
        self.table.clearSelection()
        for spec in self.fields:
            widget = self._inputs[spec.name]
            if isinstance(widget, QLineEdit):
                widget.clear()
            elif isinstance(widget, QSpinBox):
                widget.setValue(widget.minimum())
            elif isinstance(widget, QDoubleSpinBox):
                widget.setValue(widget.minimum())
            elif isinstance(widget, QDateEdit):
                widget.setDate(QDate.currentDate())
            elif isinstance(widget, QDateTimeEdit):
                widget.setDateTime(QDateTime.currentDateTime())
            elif isinstance(widget, QComboBox):
                widget.setCurrentIndex(0)

    def _apply_permissions(self) -> None:
        can_edit = self.can_edit_callback()
        self.role_label.setText(
            "Permisos: CRUD habilitado" if can_edit else "Permisos: solo lectura"
        )
        self.role_label.setStyleSheet(
            "color: #2C687B;" if can_edit else "color: #DB1A1A;"
        )
        for widget in self._inputs.values():
            widget.setEnabled(can_edit)
        self.btn_new.setEnabled(can_edit)
        self.btn_save.setEnabled(can_edit)
        self.btn_delete.setEnabled(can_edit)
