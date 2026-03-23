from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ReportTable:
    titulo: str
    columnas: list[str]
    filas: list[tuple]
    filtros: dict[str, str]
