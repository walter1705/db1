# AGENTS.md  
## Documento técnico para agente IA  
**Proyecto:** Sistema de Gestión Mundial 2026  
**Materia:** Bases de Datos I

---

## 1) Contexto general

Aplicación de escritorio para gestionar:

- Equipos
- Jugadores
- Directores técnicos
- Estadios y ciudades
- Partidos y grupos
- Usuarios del sistema
- Bitácora de accesos

**Restricciones obligatorias:**

- No usar ORM
- Usar SQL directo (queries parametrizadas)
- Mantener enfoque de aplicación de escritorio (no web)

---

## 2) Decisiones arquitectónicas

### 2.1 Tipo de aplicación
- Aplicación de escritorio
- Arquitectura monolítica modular

### 2.2 Stack tecnológico
- **Lenguaje:** Python 3.x
- **Base de datos:** SQL Server
- **Driver:** `pyodbc`
- **UI:** PySide6 (Qt for Python)

### 2.3 Acceso a datos
- Sin ORM
- SQL directo
- Patrón DAO (Data Access Object)

### 2.4 Arquitectura en capas

```text
UI (PySide6)
   ↓
Services (lógica de negocio)
   ↓
DAO (queries SQL)
   ↓
SQL Server
```

---

## 3) Estructura del proyecto

```text
project/
│
├── app/
│   ├── main.py
│   ├── ui/
│   │   ├── login/
│   │   ├── dashboard/
│   │   ├── equipos/
│   │   ├── jugadores/
│   │   └── reportes/
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── usuario_service.py
│   │   ├── equipo_service.py
│   │   ├── jugador_service.py
│   │   └── reporte_service.py
│   ├── dao/
│   │   ├── connection.py
│   │   ├── usuario_dao.py
│   │   ├── jugador_dao.py
│   │   ├── equipo_dao.py
│   │   └── partido_dao.py
│   ├── models/
│   │   ├── usuario.py
│   │   ├── jugador.py
│   │   ├── equipo.py
│   │   └── partido.py
│   └── utils/
│       ├── security.py
│       ├── session.py
│       └── pdf_generator.py
│
└── database/
    ├── schema.sql
    ├── procedures.sql
    └── seed.sql
```

---

## 4) Seguridad

### 4.1 Autenticación
- Login con usuario y contraseña
- Validación contra base de datos

### 4.2 Contraseñas
- Usar `bcrypt`
- Nunca guardar contraseñas en texto plano
- Usar salt automático

### 4.3 Control de acceso (RBAC)

**Roles:**
- Administrador
- Tradicional
- Esporádico

| Acción         | Admin | Tradicional | Esporádico |
|----------------|:-----:|:-----------:|:----------:|
| CRUD           |   ✔   |      ✔      |     ✖      |
| Consultas      |   ✔   |      ✔      |     ✔      |
| Reportes       |   ✔   |      ✔      |     ✔      |
| Crear usuarios |   ✔   |      ✖      |     ✖      |

### 4.4 Prevención de SQL Injection
- Uso obligatorio de queries parametrizadas

```python
cursor.execute("SELECT * FROM Usuario WHERE username = ?", (username,))
```

---

## 5) Manejo de sesión

- Implementación tipo Singleton en memoria

```python
class Session:
    user = None
    bitacora_id = None
```

**Responsabilidades:**
- Guardar usuario autenticado
- Asociar registro de bitácora
- Control global de acceso

---

## 6) Base de datos

### 6.1 SGBD
- SQL Server

### 6.2 Adaptación de scripts
El script original no es compatible con SQL Server. Ajustes requeridos:

| Original       | SQL Server |
|----------------|------------|
| AUTO_INCREMENT | IDENTITY   |
| ENUM           | CHECK      |
| TIMESTAMPDIFF  | DATEDIFF   |
| DELIMITER      | No aplica  |

### 6.3 Estrategia de acceso
- **Híbrida**
  - Procedimientos almacenados: consultas complejas
  - Queries directas: operaciones CRUD

---

## 7) Reportes

### 7.1 Generación
- Librería: `reportlab`

### 7.2 Tipos
- Reportes en UI (tablas)
- Exportación a PDF

---

## 8) Funcionalidades principales

### 8.1 Autenticación
- Login
- Registro en bitácora

### 8.2 Gestión de usuarios
- Creación de usuarios (solo admin)
- Gestión de roles

### 8.3 CRUD
- Equipos
- Jugadores
- Estadios
- Partidos
- Otros catálogos necesarios

### 8.4 Consultas obligatorias
- Jugador más costoso por confederación
- Partidos por estadio
- Equipo más costoso por país anfitrión
- Jugadores menores de 21 años

### 8.5 Reportes
- Bitácora
- Filtros de jugadores
- Valor de equipos
- Equipos por país anfitrión

---

## 9) Decisiones clave (resumen)

- Desktop en lugar de web
- PySide6 en lugar de Tkinter
- `pyodbc` para conexión
- `bcrypt` para seguridad
- DAO en lugar de ORM
- SQL Server (con scripts adaptados)
- Arquitectura por capas
- SQL híbrido (procedimientos + queries)

---

## 10) Alcance técnico

**Complejidad:** Media-Alta

Incluye:
- Más de 10 entidades
- Seguridad completa
- Consultas complejas
- Reportes PDF
- UI estructurada

---

## 11) Directrices obligatorias para el agente IA

El agente debe:

1. Generar código modular.
2. Respetar arquitectura DAO.
3. No usar ORM.
4. Usar queries parametrizadas.
5. Separar lógica de UI.
6. Mantener compatibilidad con SQL Server.
7. No introducir frameworks web.
8. Mantener seguridad (`bcrypt` + RBAC).
9. Seguir la estructura de carpetas definida.
10. Priorizar claridad sobre abstracción innecesaria.

---

## 12) Próximos pasos

1. Adaptar esquema SQL a SQL Server.
2. Configurar conexión con `pyodbc`.
3. Implementar autenticación.
4. Implementar bitácora.
5. Construir UI base (login + dashboard).
6. Implementar primer CRUD (Equipos).
