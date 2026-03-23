from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication, QMessageBox

from app.config import DatabaseSettings
from app.dao.bitacora_dao import BitacoraDAO
from app.dao.catalogo_dao import CatalogoDAO
from app.dao.ciudad_dao import CiudadDAO
from app.dao.confederacion_dao import ConfederacionDAO
from app.dao.consulta_dao import ConsultaDAO
from app.dao.connection import DatabaseConnection
from app.dao.director_tecnico_dao import DirectorTecnicoDAO
from app.dao.equipo_grupo_dao import EquipoGrupoDAO
from app.dao.equipo_dao import EquipoDAO
from app.dao.estadio_dao import EstadioDAO
from app.dao.grupo_dao import GrupoDAO
from app.dao.jugador_dao import JugadorDAO
from app.dao.partido_dao import PartidoDAO
from app.dao.reporte_dao import ReporteDAO
from app.dao.usuario_admin_dao import UsuarioAdminDAO
from app.dao.usuario_dao import UsuarioDAO
from app.services.auth_service import AuthService, AuthenticationError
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
from app.ui.dashboard.dashboard_window import DashboardWindow
from app.ui.login.login_window import LoginWindow
from app.ui.theme import build_app_stylesheet


class ApplicationController:
    def __init__(self) -> None:
        settings = DatabaseSettings.from_env()
        database = DatabaseConnection(settings)

        usuario_dao = UsuarioDAO(database)
        bitacora_dao = BitacoraDAO(database)
        equipo_dao = EquipoDAO(database)
        jugador_dao = JugadorDAO(database)
        director_tecnico_dao = DirectorTecnicoDAO(database)
        confederacion_dao = ConfederacionDAO(database)
        ciudad_dao = CiudadDAO(database)
        estadio_dao = EstadioDAO(database)
        grupo_dao = GrupoDAO(database)
        equipo_grupo_dao = EquipoGrupoDAO(database)
        partido_dao = PartidoDAO(database)
        usuario_admin_dao = UsuarioAdminDAO(database)
        consulta_dao = ConsultaDAO(database)
        reporte_dao = ReporteDAO(database)
        catalogo_dao = CatalogoDAO(database)

        self.auth_service = AuthService(usuario_dao, bitacora_dao)
        self.equipo_service = EquipoService(equipo_dao)
        self.jugador_service = JugadorService(jugador_dao)
        self.director_tecnico_service = DirectorTecnicoService(director_tecnico_dao)
        self.confederacion_service = ConfederacionService(confederacion_dao)
        self.ciudad_service = CiudadService(ciudad_dao)
        self.estadio_service = EstadioService(estadio_dao)
        self.grupo_service = GrupoService(grupo_dao)
        self.equipo_grupo_service = EquipoGrupoService(equipo_grupo_dao)
        self.partido_service = PartidoService(partido_dao)
        self.usuario_service = UsuarioService(usuario_admin_dao)
        self.consulta_service = ConsultaService(consulta_dao)
        self.reporte_service = ReporteService(reporte_dao)
        self.catalogo_service = CatalogoService(catalogo_dao)

        self.login_window: LoginWindow | None = None
        self.dashboard_window: DashboardWindow | None = None

    def show_login(self) -> None:
        self.login_window = LoginWindow(self.auth_service, self.show_dashboard)
        self.login_window.show()

    def show_dashboard(self) -> None:
        if self.login_window is not None:
            self.login_window.close()
            self.login_window = None

        self.dashboard_window = DashboardWindow(
            auth_service=self.auth_service,
            equipo_service=self.equipo_service,
            jugador_service=self.jugador_service,
            director_tecnico_service=self.director_tecnico_service,
            confederacion_service=self.confederacion_service,
            ciudad_service=self.ciudad_service,
            estadio_service=self.estadio_service,
            grupo_service=self.grupo_service,
            equipo_grupo_service=self.equipo_grupo_service,
            partido_service=self.partido_service,
            usuario_service=self.usuario_service,
            consulta_service=self.consulta_service,
            reporte_service=self.reporte_service,
            catalogo_service=self.catalogo_service,
            on_logout=self.handle_logout,
        )
        self.dashboard_window.show()

    def handle_logout(self) -> None:
        try:
            self.auth_service.logout()
        except AuthenticationError as exc:
            QMessageBox.warning(None, "Bitácora", str(exc))

        if self.dashboard_window is not None:
            self.dashboard_window.close()
            self.dashboard_window = None

        self.show_login()


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Sistema Mundial 2026")
    app.setStyleSheet(build_app_stylesheet())

    controller = ApplicationController()
    controller.show_login()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
