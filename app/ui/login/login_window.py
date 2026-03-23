from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from app.services.auth_service import AuthService, AuthenticationError


class LoginWindow(QWidget):
    def __init__(self, auth_service: AuthService, on_login_success: Callable[[], None]) -> None:
        super().__init__()
        self.auth_service = auth_service
        self.on_login_success = on_login_success

        self.setWindowTitle("Ingreso al Sistema Mundial 2026")
        self.setMinimumWidth(420)

        self.username_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.login_button = QPushButton("Iniciar sesión")

        self.login_button.clicked.connect(self.handle_login)
        self.password_input.returnPressed.connect(self.handle_login)

        self._build_ui()

    def _build_ui(self) -> None:
        title = QLabel("Sistema de Gestión Mundial 2026")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setObjectName("titleLabel")

        subtitle = QLabel("Acceso con usuario y contraseña")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setObjectName("subtitleLabel")

        form_layout = QFormLayout()
        form_layout.addRow("Usuario", self.username_input)
        form_layout.addRow("Contraseña", self.password_input)

        actions = QHBoxLayout()
        actions.addStretch()
        actions.addWidget(self.login_button)

        layout = QVBoxLayout()
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(18)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addLayout(form_layout)
        layout.addLayout(actions)

        self.setLayout(layout)

    def handle_login(self) -> None:
        nombre_usuario = self.username_input.text()
        contrasena = self.password_input.text()

        try:
            self.auth_service.login(nombre_usuario, contrasena)
        except AuthenticationError as exc:
            QMessageBox.warning(self, "Autenticación", str(exc))
            return
        except Exception as exc:
            QMessageBox.critical(self, "Error", f"No fue posible iniciar sesión.\n{exc}")
            return

        self.on_login_success()
