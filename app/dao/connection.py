from __future__ import annotations

from contextlib import contextmanager

import pyodbc

from app.config import DatabaseSettings


class DatabaseConnection:
    def __init__(self, settings: DatabaseSettings) -> None:
        self.settings = settings

    def build_connection_string(self) -> str:
        parts = [
            f"DRIVER={{{self.settings.driver}}}",
            f"SERVER={self.settings.server}",
            f"DATABASE={self.settings.database}",
            f"Encrypt={'yes' if self.settings.encrypt else 'no'}",
            (
                f"TrustServerCertificate={'yes' if self.settings.trust_server_certificate else 'no'}"
            ),
        ]

        if self.settings.trusted_connection:
            parts.append("Trusted_Connection=yes")
        else:
            parts.extend(
                [
                    f"UID={self.settings.username}",
                    f"PWD={self.settings.password}",
                ]
            )

        return ";".join(parts)

    @contextmanager
    def connect(self):
        connection = pyodbc.connect(
            self.build_connection_string(),
            timeout=self.settings.timeout,
        )
        try:
            yield connection
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()
