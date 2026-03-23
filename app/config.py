from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os


ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT_DIR / ".env"


def load_env_file(env_path: Path = ENV_FILE) -> None:
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        os.environ[key.strip()] = value.strip()


@dataclass(slots=True)
class DatabaseSettings:
    server: str = "localhost"
    database: str = "Mundial2026"
    username: str = ""
    password: str = ""
    driver: str = "ODBC Driver 18 for SQL Server"
    trusted_connection: bool = False
    encrypt: bool = False
    trust_server_certificate: bool = True
    timeout: int = 5

    @classmethod
    def from_env(cls) -> "DatabaseSettings":
        load_env_file()

        return cls(
            server=os.getenv("DB_SERVER", cls.server),
            database=os.getenv("DB_DATABASE", cls.database),
            username=os.getenv("DB_USERNAME", cls.username),
            password=os.getenv("DB_PASSWORD", cls.password),
            driver=os.getenv("DB_DRIVER", cls.driver),
            trusted_connection=os.getenv("DB_TRUSTED_CONNECTION", "no").lower() in {"1", "true", "yes", "si"},
            encrypt=os.getenv("DB_ENCRYPT", "no").lower() in {"1", "true", "yes", "si"},
            trust_server_certificate=os.getenv("DB_TRUST_SERVER_CERTIFICATE", "yes").lower()
            in {"1", "true", "yes", "si"},
            timeout=int(os.getenv("DB_TIMEOUT", str(cls.timeout))),
        )
