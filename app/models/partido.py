from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class Partido:
    id_partido: int
    fecha_hora: datetime
    id_estadio: int
    id_grupo: int
    id_equipo_local: int
    id_equipo_visitante: int
    goles_local: int
    goles_visitante: int
