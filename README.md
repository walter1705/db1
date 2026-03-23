# Sistema de Gestión Mundial 2026

Aplicación de escritorio en Python para administrar información del Mundial 2026 con SQL Server, `pyodbc` y PySide6.

## Estado actual

Implementación funcional completa por módulos:

- autenticación y bitácora
- dashboard con menú lateral por módulos
- CRUD de equipos, jugadores, directores técnicos, confederaciones, ciudades, estadios, grupos, asignación equipo-grupo, partidos y usuarios
- consultas obligatorias desde procedimientos almacenados
- reportes en tabla + exportación PDF con `reportlab`
- RBAC aplicado por rol (`Administrador`, `Tradicional`, `Esporadico`)

## Estructura principal

```text
app/
database/
requirements.txt
```

## Configuración

1. Crear entorno virtual.
2. Instalar dependencias con `pip install -r requirements.txt`.
3. Copiar `.env.example` a `.env` y ajustar la conexión.
4. Ejecutar `database/database.sql` y luego `database/seed.sql` en SQL Server.
5. Iniciar la app con `python -m app.main`.

## Credencial inicial

El script `database/database.sql` deja un usuario administrador inicial:

- usuario: `admin`
- contraseña: `admin123`
