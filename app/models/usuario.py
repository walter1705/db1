from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class Usuario:
    id_usuario: int
    nombre_usuario: str
    contrasena_hash: str
    tipo_usuario: str
    fecha_creacion: datetime
