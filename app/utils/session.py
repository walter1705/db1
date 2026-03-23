from __future__ import annotations

from app.models.usuario import Usuario


class Session:
    user: Usuario | None = None
    bitacora_id: int | None = None

    @classmethod
    def start(cls, user: Usuario, bitacora_id: int) -> None:
        cls.user = user
        cls.bitacora_id = bitacora_id

    @classmethod
    def clear(cls) -> None:
        cls.user = None
        cls.bitacora_id = None
