from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(slots=True)
class Jugador:
    id_jugador: int
    nombre: str
    fecha_nacimiento: date
    posicion: str
    peso: float
    estatura: float
    valor_mercado: float
    id_equipo: int
