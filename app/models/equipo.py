from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Equipo:
    id_equipo: int
    nombre: str
    pais: str
    valor_total_equipo: float
    id_confederacion: int
    nombre_confederacion: str
