from __future__ import annotations

from collections.abc import Callable

from PySide6.QtGui import QCloseEvent
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from app.services.catalogo_service import CatalogoService
from app.services.ciudad_service import CiudadService
from app.services.confederacion_service import ConfederacionService
from app.services.consulta_service import ConsultaService
from app.services.director_tecnico_service import DirectorTecnicoService
from app.services.equipo_grupo_service import EquipoGrupoService
from app.services.equipo_service import EquipoService
from app.services.estadio_service import EstadioService
from app.services.grupo_service import GrupoService
from app.services.jugador_service import JugadorService
from app.services.partido_service import PartidoService
from app.services.reporte_service import ReporteService
from app.services.usuario_service import UsuarioService
from app.ui.ciudades_estadios.ciudades_estadios_widget import CiudadesEstadiosWidget
from app.ui.confederaciones.confederaciones_widget import ConfederacionesWidget
from app.ui.consultas.consultas_widget import ConsultasWidget
from app.ui.directores.directores_widget import DirectoresWidget
from app.ui.equipos.equipos_widget import EquiposWidget
from app.ui.grupos.grupos_widget import GruposWidget
from app.ui.jugadores.jugadores_widget import JugadoresWidget
from app.ui.partidos.partidos_widget import PartidosWidget
from app.ui.reportes.reportes_widget import ReportesWidget
from app.ui.usuarios.usuarios_widget import UsuariosWidget
from app.utils.session import Session


class DashboardWindow(QMainWindow):
    def __init__(
        self,
        auth_service,
        equipo_service: EquipoService,
        jugador_service: JugadorService,
        director_tecnico_service: DirectorTecnicoService,
        confederacion_service: ConfederacionService,
        ciudad_service: CiudadService,
        estadio_service: EstadioService,
        grupo_service: GrupoService,
        equipo_grupo_service: EquipoGrupoService,
        partido_service: PartidoService,
        usuario_service: UsuarioService,
        consulta_service: ConsultaService,
        reporte_service: ReporteService,
        catalogo_service: CatalogoService,
        on_logout: Callable[[], None],
    ) -> None:
        super().__init__()
        self.auth_service = auth_service
        self.on_logout = on_logout
        self._logout_processed = False

        self.setWindowTitle("Dashboard | Sistema Mundial 2026")
        self.resize(1280, 760)

        self.menu = QListWidget()
        self.stack = QStackedWidget()

        self._build_ui(
            equipo_service=equipo_service,
            jugador_service=jugador_service,
            director_tecnico_service=director_tecnico_service,
            confederacion_service=confederacion_service,
            ciudad_service=ciudad_service,
            estadio_service=estadio_service,
            grupo_service=grupo_service,
            equipo_grupo_service=equipo_grupo_service,
            partido_service=partido_service,
            usuario_service=usuario_service,
            consulta_service=consulta_service,
            reporte_service=reporte_service,
            catalogo_service=catalogo_service,
        )

    def _build_ui(self, **services) -> None:
        usuario = Session.user
        nombre_usuario = usuario.nombre_usuario if usuario else "Sin sesión"
        tipo_usuario = usuario.tipo_usuario if usuario else "Desconocido"

        title = QLabel("Panel principal")
        title.setObjectName("titleLabel")

        session_info = QLabel(f"Usuario: {nombre_usuario} | Rol: {tipo_usuario}")
        session_info.setObjectName("subtitleLabel")

        logout_button = QPushButton("Cerrar sesión")
        logout_button.clicked.connect(self.handle_logout)

        header = QHBoxLayout()
        header.addWidget(title)
        header.addStretch()
        header.addWidget(logout_button)

        modules: list[tuple[str, QWidget, bool]] = [
            ("Equipos", EquiposWidget(services["equipo_service"]), True),
            ("Jugadores", JugadoresWidget(services["jugador_service"], services["catalogo_service"]), True),
            (
                "Directores Técnicos",
                DirectoresWidget(services["director_tecnico_service"], services["catalogo_service"]),
                True,
            ),
            ("Confederaciones", ConfederacionesWidget(services["confederacion_service"]), True),
            (
                "Ciudades y Estadios",
                CiudadesEstadiosWidget(
                    services["ciudad_service"],
                    services["estadio_service"],
                    services["catalogo_service"],
                ),
                True,
            ),
            (
                "Grupos y Asignación",
                GruposWidget(
                    services["grupo_service"],
                    services["equipo_grupo_service"],
                    services["catalogo_service"],
                ),
                True,
            ),
            ("Partidos", PartidosWidget(services["partido_service"], services["catalogo_service"]), True),
            ("Consultas obligatorias", ConsultasWidget(services["consulta_service"], services["catalogo_service"]), True),
            ("Reportes", ReportesWidget(services["reporte_service"], services["catalogo_service"]), True),
            (
                "Usuarios",
                UsuariosWidget(services["usuario_service"]),
                (Session.user is not None and Session.user.tipo_usuario == "Administrador"),
            ),
        ]

        for label, widget, enabled in modules:
            if not enabled:
                continue
            self.stack.addWidget(widget)
            self.menu.addItem(QListWidgetItem(label))

        self.menu.currentRowChanged.connect(self.stack.setCurrentIndex)
        if self.menu.count() > 0:
            self.menu.setCurrentRow(0)

        body = QHBoxLayout()
        body.addWidget(self.menu, 1)
        body.addWidget(self.stack, 4)

        central_layout = QVBoxLayout()
        central_layout.setContentsMargins(18, 18, 18, 18)
        central_layout.setSpacing(10)
        central_layout.addLayout(header)
        central_layout.addWidget(session_info)
        central_layout.addLayout(body)

        central_widget = QWidget()
        central_widget.setLayout(central_layout)
        self.setCentralWidget(central_widget)

    def handle_logout(self) -> None:
        if self._logout_processed:
            return
        self._logout_processed = True
        self.on_logout()

    def closeEvent(self, event: QCloseEvent) -> None:
        if not self._logout_processed:
            try:
                self.auth_service.logout()
            except Exception as exc:
                QMessageBox.warning(self, "Bitácora", f"No fue posible cerrar la sesión.\n{exc}")
        event.accept()
