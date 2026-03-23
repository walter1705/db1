from __future__ import annotations

try:
    import bcrypt
except ImportError:
    bcrypt = None


class SecurityDependencyError(RuntimeError):
    pass


def _require_bcrypt() -> None:
    if bcrypt is None:
        raise SecurityDependencyError(
            "La dependencia 'bcrypt' no está instalada. Ejecuta: pip install -r requirements.txt"
        )


def hash_password(password: str) -> str:
    _require_bcrypt()
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    _require_bcrypt()
    return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
