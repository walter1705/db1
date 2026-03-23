from __future__ import annotations

from app.dao.catalogo_dao import CatalogoDAO
from app.services.base_service import BaseService


class CatalogoService(BaseService):
    def __init__(self, catalogo_dao: CatalogoDAO) -> None:
        self.catalogo_dao = catalogo_dao

    def equipos(self) -> list[tuple[int, str]]:
        self.require_query()
        return self.catalogo_dao.listar_equipos()

    def confederaciones(self) -> list[tuple[int, str]]:
        self.require_query()
        return self.catalogo_dao.listar_confederaciones()

    def paises_anfitrion(self) -> list[tuple[int, str]]:
        self.require_query()
        return self.catalogo_dao.listar_paises_anfitrion()

    def ciudades(self) -> list[tuple[int, str]]:
        self.require_query()
        return self.catalogo_dao.listar_ciudades()

    def estadios(self) -> list[tuple[int, str]]:
        self.require_query()
        return self.catalogo_dao.listar_estadios()

    def grupos(self) -> list[tuple[int, str]]:
        self.require_query()
        return self.catalogo_dao.listar_grupos()
