from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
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
from app.services.usuario_service import UsuarioService


class UsuariosWidget(QWidget):
    def __init__(self, usuario_service: UsuarioService) -> None:
        super().__init__()
        self.usuario_service = usuario_service
        self.selected_id: int | None = None

        self.role_label = QLabel("")
        self.table = QTableWidget(0, 4)

        self.username_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.role_combo = QComboBox()
        for role in ["Administrador", "Tradicional", "Esporadico"]:
            self.role_combo.addItem(role, role)

        self.btn_new = QPushButton("Nuevo")
        self.btn_save = QPushButton("Guardar")
        self.btn_delete = QPushButton("Eliminar")

        self._build_ui()
        self._load_users()
        self._apply_permissions()

    def _build_ui(self) -> None:
        self.table.setHorizontalHeaderLabels(["ID", "Usuario", "Rol", "Creación"])
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.itemSelectionChanged.connect(self._on_selected)
        self.table.horizontalHeader().setStretchLastSection(True)

        form_box = QGroupBox("Gestión de usuarios (solo admin)")
        form_layout = QFormLayout()
        form_layout.addRow("Usuario", self.username_input)
        form_layout.addRow("Contraseña", self.password_input)
        form_layout.addRow("Rol", self.role_combo)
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
        layout.addWidget(self.role_label)
        layout.addWidget(self.table)
        layout.addWidget(form_box)
        layout.addLayout(actions)
        self.setLayout(layout)

    def _load_users(self) -> None:
        users = self.usuario_service.listar()
        self.table.setRowCount(len(users))
        for row_idx, user in enumerate(users):
            values = [
                user["id_usuario"],
                user["nombre_usuario"],
                user["tipo_usuario"],
                user["fecha_creacion"],
            ]
            for col_idx, value in enumerate(values):
                item = QTableWidgetItem(str(value))
                if col_idx == 0:
                    item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row_idx, col_idx, item)
        self.table.resizeColumnsToContents()

    def _on_selected(self) -> None:
        selected = self.table.selectedItems()
        if not selected:
            return
        row = selected[0].row()
        self.selected_id = int(self.table.item(row, 0).text())
        self.username_input.setText(self.table.item(row, 1).text())
        role = self.table.item(row, 2).text()
        idx = self.role_combo.findText(role)
        if idx >= 0:
            self.role_combo.setCurrentIndex(idx)
        self.password_input.clear()

    def _save(self) -> None:
        try:
            username = self.username_input.text().strip()
            password = self.password_input.text().strip()
            role = self.role_combo.currentData()
            if self.selected_id is None:
                self.usuario_service.crear(username, password, role)
            else:
                self.usuario_service.actualizar_rol(self.selected_id, role)
                if password:
                    self.usuario_service.actualizar_password(self.selected_id, password)
        except (AuthorizationError, ValidationError) as exc:
            QMessageBox.warning(self, "Usuarios", str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, "Usuarios", f"No fue posible guardar.\n{exc}")
            return

        self._load_users()
        self._clear_form()

    def _delete(self) -> None:
        if self.selected_id is None:
            QMessageBox.information(self, "Usuarios", "Selecciona un usuario para eliminar.")
            return
        try:
            self.usuario_service.eliminar(self.selected_id)
        except (AuthorizationError, ValidationError) as exc:
            QMessageBox.warning(self, "Usuarios", str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, "Usuarios", f"No fue posible eliminar.\n{exc}")
            return

        self._load_users()
        self._clear_form()

    def _clear_form(self) -> None:
        self.selected_id = None
        self.table.clearSelection()
        self.username_input.clear()
        self.password_input.clear()
        self.role_combo.setCurrentIndex(0)

    def _apply_permissions(self) -> None:
        can_edit = self.usuario_service.can_manage_users()
        self.role_label.setText(
            "Permisos: gestión de usuarios habilitada"
            if can_edit
            else "Permisos: solo lectura (módulo admin)"
        )
        self.role_label.setStyleSheet("color: #2C687B;" if can_edit else "color: #DB1A1A;")
        for widget in [self.username_input, self.password_input, self.role_combo]:
            widget.setEnabled(can_edit)
        self.btn_new.setEnabled(can_edit)
        self.btn_save.setEnabled(can_edit)
        self.btn_delete.setEnabled(can_edit)
