from __future__ import annotations

from datetime import date

from app.dao.jugador_dao import JugadorDAO
from app.services.base_service import BaseService, ValidationError


class JugadorService(BaseService):
    def __init__(self, jugador_dao: JugadorDAO) -> None:
        self.jugador_dao = jugador_dao

    def listar(self, id_equipo: int | None = None) -> list[dict]:
        self.require_query()
        return self.jugador_dao.listar(id_equipo=id_equipo)

    def crear(
        self,
        nombre: str,
        fecha_nacimiento: date,
        posicion: str,
        peso: float,
        estatura: float,
        valor_mercado: float,
        id_equipo: int,
    ) -> int:
        self.require_crud()
        self._validar(nombre, fecha_nacimiento, posicion, peso, estatura, valor_mercado, id_equipo)
        return self.jugador_dao.crear(
            nombre.strip(),
            fecha_nacimiento,
            posicion.strip(),
            peso,
            estatura,
            valor_mercado,
            id_equipo,
        )

    def actualizar(
        self,
        id_jugador: int,
        nombre: str,
        fecha_nacimiento: date,
        posicion: str,
        peso: float,
        estatura: float,
        valor_mercado: float,
        id_equipo: int,
    ) -> None:
        self.require_crud()
        self._validar(nombre, fecha_nacimiento, posicion, peso, estatura, valor_mercado, id_equipo)
        self.jugador_dao.actualizar(
            id_jugador,
            nombre.strip(),
            fecha_nacimiento,
            posicion.strip(),
            peso,
            estatura,
            valor_mercado,
            id_equipo,
        )

    def eliminar(self, id_jugador: int) -> None:
        self.require_crud()
        self.jugador_dao.eliminar(id_jugador)

    @staticmethod
    def _validar(
        nombre: str,
        fecha_nacimiento: date | None,
        posicion: str,
        peso: float,
        estatura: float,
        valor_mercado: float,
        id_equipo: int | None,
    ) -> None:
        if not nombre.strip():
            raise ValidationError("El nombre del jugador es obligatorio.")
        if fecha_nacimiento is None:
            raise ValidationError("La fecha de nacimiento es obligatoria.")
        if not posicion.strip():
            raise ValidationError("La posición del jugador es obligatoria.")
        if peso <= 0:
            raise ValidationError("El peso debe ser mayor a 0.")
        if estatura <= 0:
            raise ValidationError("La estatura debe ser mayor a 0.")
        if valor_mercado < 0:
            raise ValidationError("El valor de mercado no puede ser negativo.")
        if id_equipo is None:
            raise ValidationError("Debes seleccionar un equipo.")
