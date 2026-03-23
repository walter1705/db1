# AI SPECIFICATION DOCUMENT
## Proyecto: Sistema Mundial 2026
## Tipo: Especificación estructurada para agente de IA

---

# 1. SYSTEM_OVERVIEW

Sistema de gestión del Mundial 2026.

Dominio:
- Gestión deportiva (equipos, jugadores, partidos)
- Gestión logística (ciudades, estadios)
- Seguridad (usuarios, bitácora)

Objetivo:
Permitir almacenamiento, consulta, gestión y reporte de información del torneo.

---

# 2. HARD_CONSTRAINTS

- NO ORM permitido
- Uso exclusivo de SQL directo
- Arquitectura de escritorio (no web)
- Base de datos relacional obligatoria
- Implementar control de acceso por roles

---

# 3. DOMAIN_ENTITIES

## 3.1 Core Entities

- Usuario
- Bitacora
- Confederacion
- Equipo
- Jugador
- DirectorTecnico
- PaisAnfitrion
- Ciudad
- Estadio
- Grupo
- Partido
- Equipo_Grupo (tabla intermedia)

---

## 3.2 ENTITY_RELATIONSHIPS

- Usuario 1:N Bitacora
- Confederacion 1:N Equipo
- Equipo 1:1 DirectorTecnico
- Equipo 1:N Jugador
- Equipo N:M Grupo (via Equipo_Grupo)
- Grupo 1:N Partido
- Estadio 1:N Partido
- Ciudad 1:N Estadio
- PaisAnfitrion 1:N Ciudad
- Partido involucra 2 equipos (local/visitante)

---

# 4. FUNCTIONAL_REQUIREMENTS

## 4.1 AUTHENTICATION

- Login con username/password
- Validación contra DB
- Registro en bitácora:
  - fecha_hora_ingreso
  - fecha_hora_salida

---

## 4.2 AUTHORIZATION (RBAC)

Roles:
- Administrador
- Tradicional
- Esporadico

Permisos:

Administrador:
- CRUD completo
- Gestión de usuarios

Tradicional:
- CRUD de datos
- Consultas
- Reportes

Esporadico:
- Solo consultas
- Solo reportes

---

## 4.3 CRUD_OPERATIONS

Debe existir CRUD para:

- Equipos
- Jugadores
- Directores técnicos
- Estadios
- Ciudades
- Grupos
- Partidos
- Confederaciones

---

## 4.4 REQUIRED_QUERIES

Q1:
Jugador más costoso por confederación

Q2:
Partidos en un estadio específico

Q3:
Equipo más costoso por país anfitrión

Q4:
Cantidad de jugadores < 21 años por equipo

---

## 4.5 REPORTS

R1:
Usuarios que ingresaron/salieron en rango de fecha

R2:
Jugadores filtrados por:
- peso
- estatura
- equipo

R3:
Valor total de jugadores por equipo y confederación

R4:
Equipos que juegan en cada país anfitrión

Output:
- Tabla en UI
- Exportación a PDF

---

# 5. DATABASE_SPEC

## 5.1 DATA_INTEGRITY

- FK obligatorias
- CHECK constraints:
  - peso > 0
  - estatura válida
  - goles >= 0
  - equipos diferentes en partido
- UNIQUE:
  - username
  - relación 1:1 DT-Equipo

---

## 5.2 BUSINESS_RULES

- 12 grupos obligatorios (A–L)
- Equipos asignados a grupos
- Cada partido pertenece a un grupo
- Bitácora depende de usuario

---

## 5.3 PERFORMANCE

- Indexar:
  - jugador(id_equipo, valor)
  - partido(fecha, estadio)
  - bitacora(fechas)

---

# 6. SQL_LOGIC

## 6.1 Query Patterns

- GROUP BY para agregaciones
- JOIN múltiples (3–5 tablas)
- Subqueries para máximos
- Filtros dinámicos (reportes)

---

## 6.2 STORED_PROCEDURES

Debe soportar:

- SP jugador más costoso
- SP partidos por estadio
- SP equipo más costoso por país
- SP jugadores < 21

---

## 6.3 TRIGGERS

Actualizar automáticamente:
- valor_total_equipo al modificar jugadores

---

## 6.4 FUNCTIONS

Ejemplo requerido:
- cálculo de edad desde fecha_nacimiento

---

# 7. SECURITY_REQUIREMENTS

- Password hashing (NO texto plano)
- Prevención SQL Injection:
  - queries parametrizadas
- Control de acceso en capa lógica

---

# 8. APPLICATION_FLOW

## 8.1 LOGIN_FLOW

1. Usuario ingresa credenciales
2. Validación contra DB
3. Crear registro en Bitacora
4. Iniciar sesión en memoria
5. Redirigir a dashboard

---

## 8.2 MAIN_FLOW

- Mostrar menú según rol
- Habilitar/deshabilitar acciones

---

## 8.3 EXIT_FLOW

- Capturar evento de cierre
- Actualizar fecha_salida en bitácora

---

# 9. UI_REQUIREMENTS

- Interfaz basada en formularios
- Tablas para visualización
- Inputs para filtros
- Menú dinámico según rol

---

# 10. OUTPUT_CONSTRAINTS_FOR_AI

El agente debe:

- Generar SQL compatible con el SGBD objetivo
- Usar queries parametrizadas
- No usar ORM
- Separar:
  - acceso a datos
  - lógica de negocio
  - interfaz
- Implementar RBAC correctamente
- Evitar lógica en la UI
- Implementar manejo de errores básico

---

# 11. COMPLEXITY_PROFILE

Nivel: Medio-Alto

Razones:
- +10 entidades
- relaciones complejas
- queries avanzadas
- seguridad + bitácora
- reportes

---

# 12. KNOWN_ISSUES_IN_SOURCE_DOC

- SQL orientado a MySQL/PostgreSQL
- No directamente compatible con SQL Server
- Uso de ENUM no estándar
- Uso de DELIMITER (no portable)

---

# 13. NORMALIZED_GOAL

Construir una aplicación que:

- Gestione entidades del mundial
- Aplique seguridad por roles
- Ejecute consultas complejas
- Genere reportes
- Mantenga integridad de datos

---
