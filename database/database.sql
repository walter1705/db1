-- =====================================================
-- CREACIÓN DE LA BASE DE DATOS
-- =====================================================
IF DB_ID('Mundial2026') IS NULL
    CREATE DATABASE Mundial2026;
GO

USE Mundial2026;
GO

-- =====================================================
-- TABLAS PRINCIPALES
-- =====================================================

CREATE TABLE Usuario (
    id_usuario INT IDENTITY(1,1) PRIMARY KEY,
    nombre_usuario VARCHAR(50) UNIQUE NOT NULL,
    contrasena_hash VARCHAR(255) NOT NULL,
    tipo_usuario VARCHAR(20) NOT NULL CHECK (tipo_usuario IN ('Administrador','Tradicional','Esporadico')),
    fecha_creacion DATETIME DEFAULT GETDATE()
);

CREATE TABLE Confederacion (
    id_confederacion INT IDENTITY(1,1) PRIMARY KEY,
    nombre VARCHAR(100) UNIQUE NOT NULL,
    siglas VARCHAR(10) UNIQUE NOT NULL
);

CREATE TABLE PaisAnfitrion (
    id_pais_anfitrion INT IDENTITY(1,1) PRIMARY KEY,
    nombre VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE Grupo (
    id_grupo INT IDENTITY(1,1) PRIMARY KEY,
    nombre_grupo CHAR(1) UNIQUE NOT NULL CHECK (nombre_grupo IN ('A','B','C','D','E','F','G','H','I','J','K','L'))
);

-- =====================================================
-- TABLAS CON DEPENDENCIAS
-- =====================================================

CREATE TABLE Equipo (
    id_equipo INT IDENTITY(1,1) PRIMARY KEY,
    nombre VARCHAR(100) UNIQUE NOT NULL,
    pais VARCHAR(100) NOT NULL,
    valor_total_equipo DECIMAL(15,2) DEFAULT 0,
    id_confederacion INT NOT NULL,
    FOREIGN KEY (id_confederacion) REFERENCES Confederacion(id_confederacion)
);

CREATE TABLE DirectorTecnico (
    id_dt INT IDENTITY(1,1) PRIMARY KEY,
    nombre VARCHAR(200) NOT NULL,
    nacionalidad VARCHAR(100) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    id_equipo INT UNIQUE NOT NULL,
    FOREIGN KEY (id_equipo) REFERENCES Equipo(id_equipo)
);

CREATE TABLE Jugador (
    id_jugador INT IDENTITY(1,1) PRIMARY KEY,
    nombre VARCHAR(200) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    posicion VARCHAR(50) NOT NULL,
    peso DECIMAL(5,2) NOT NULL CHECK (peso > 0 AND peso < 200),
    estatura DECIMAL(3,2) NOT NULL CHECK (estatura > 0 AND estatura < 2.50),
    valor_mercado DECIMAL(15,2) NOT NULL CHECK (valor_mercado >= 0),
    id_equipo INT NOT NULL,
    FOREIGN KEY (id_equipo) REFERENCES Equipo(id_equipo)
);

CREATE TABLE Ciudad (
    id_ciudad INT IDENTITY(1,1) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    id_pais_anfitrion INT NOT NULL,
    UNIQUE (nombre, id_pais_anfitrion),
    FOREIGN KEY (id_pais_anfitrion) REFERENCES PaisAnfitrion(id_pais_anfitrion)
);

CREATE TABLE Estadio (
    id_estadio INT IDENTITY(1,1) PRIMARY KEY,
    nombre VARCHAR(100) UNIQUE NOT NULL,
    capacidad INT NOT NULL CHECK (capacidad > 0),
    id_ciudad INT NOT NULL,
    FOREIGN KEY (id_ciudad) REFERENCES Ciudad(id_ciudad)
);

CREATE TABLE Equipo_Grupo (
    id_equipo_grupo INT IDENTITY(1,1) PRIMARY KEY,
    id_equipo INT NOT NULL,
    id_grupo INT NOT NULL,
    UNIQUE (id_equipo, id_grupo),
    FOREIGN KEY (id_equipo) REFERENCES Equipo(id_equipo),
    FOREIGN KEY (id_grupo) REFERENCES Grupo(id_grupo)
);

CREATE TABLE Partido (
    id_partido INT IDENTITY(1,1) PRIMARY KEY,
    fecha_hora DATETIME NOT NULL,
    id_estadio INT NOT NULL,
    id_grupo INT NOT NULL,
    id_equipo_local INT NOT NULL,
    id_equipo_visitante INT NOT NULL,
    goles_local INT DEFAULT 0 CHECK (goles_local >= 0),
    goles_visitante INT DEFAULT 0 CHECK (goles_visitante >= 0),
    FOREIGN KEY (id_estadio) REFERENCES Estadio(id_estadio),
    FOREIGN KEY (id_grupo) REFERENCES Grupo(id_grupo),
    FOREIGN KEY (id_equipo_local) REFERENCES Equipo(id_equipo),
    FOREIGN KEY (id_equipo_visitante) REFERENCES Equipo(id_equipo),
    CHECK (id_equipo_local <> id_equipo_visitante)
);

CREATE TABLE Bitacora (
    id_registro INT IDENTITY(1,1) PRIMARY KEY,
    id_usuario INT NOT NULL,
    fecha_hora_ingreso DATETIME DEFAULT GETDATE(),
    fecha_hora_salida DATETIME NULL,
    FOREIGN KEY (id_usuario) REFERENCES Usuario(id_usuario)
);

-- =====================================================
-- ÍNDICES
-- =====================================================

CREATE INDEX idx_jugador_equipo ON Jugador(id_equipo);
CREATE INDEX idx_jugador_valor ON Jugador(valor_mercado);
CREATE INDEX idx_partido_fecha ON Partido(fecha_hora);
CREATE INDEX idx_partido_estadio ON Partido(id_estadio);
CREATE INDEX idx_bitacora_usuario ON Bitacora(id_usuario);
CREATE INDEX idx_bitacora_ingreso ON Bitacora(fecha_hora_ingreso);
CREATE INDEX idx_bitacora_salida ON Bitacora(fecha_hora_salida);

-- =====================================================
-- INSERTS
-- =====================================================

INSERT INTO Usuario (nombre_usuario, contrasena_hash, tipo_usuario)
VALUES (
    'admin',
    '$2b$12$JZkIlYnIf6u2.BVXlTQKCuG/i6zA7OACsuwi83P7CkDl6dcZNB3vC',
    'Administrador'
);

INSERT INTO Confederacion (nombre, siglas) VALUES
('UEFA','UEFA'),
('CONMEBOL','CONMEBOL'),
('CONCACAF','CONCACAF'),
('CAF','CAF'),
('AFC','AFC'),
('OFC','OFC');

INSERT INTO PaisAnfitrion (nombre) VALUES
('México'),('Estados Unidos'),('Canadá');

INSERT INTO Grupo (nombre_grupo) VALUES
('A'),('B'),('C'),('D'),('E'),('F'),('G'),('H'),('I'),('J'),('K'),('L');
GO

-- =====================================================
-- VISTAS
-- =====================================================

CREATE VIEW vw_jugadores_completo AS
SELECT j.*, e.nombre AS equipo, c.nombre AS confederacion
FROM Jugador j
JOIN Equipo e ON j.id_equipo = e.id_equipo
JOIN Confederacion c ON e.id_confederacion = c.id_confederacion;
GO

-- =====================================================
-- FUNCIÓN
-- =====================================================

CREATE FUNCTION f_calcular_edad_jugador (@fecha DATE)
RETURNS INT
AS
BEGIN
    DECLARE @edad INT;

    SET @edad = DATEDIFF(YEAR, @fecha, GETDATE());

    IF DATEADD(YEAR, @edad, @fecha) > CAST(GETDATE() AS DATE)
        SET @edad = @edad - 1;

    RETURN @edad;
END;
GO

-- =====================================================
-- PROCEDIMIENTOS (ADAPTADOS)
-- =====================================================

CREATE PROCEDURE sp_jugador_mas_costoso_por_confederacion
AS
BEGIN
    SET NOCOUNT ON;

    SELECT c.nombre, j.nombre, j.valor_mercado
    FROM Jugador j
    JOIN Equipo e ON j.id_equipo = e.id_equipo
    JOIN Confederacion c ON e.id_confederacion = c.id_confederacion
    WHERE j.valor_mercado = (
        SELECT MAX(j2.valor_mercado)
        FROM Jugador j2
        JOIN Equipo e2 ON j2.id_equipo = e2.id_equipo
        WHERE e2.id_confederacion = c.id_confederacion
    );
END;
GO

CREATE PROCEDURE sp_partidos_por_estadio
    @id_estadio INT
AS
BEGIN
    SET NOCOUNT ON;

    SELECT
        p.id_partido,
        p.fecha_hora,
        es.nombre AS estadio,
        g.nombre_grupo,
        el.nombre AS equipo_local,
        ev.nombre AS equipo_visitante,
        p.goles_local,
        p.goles_visitante
    FROM Partido p
    JOIN Estadio es ON es.id_estadio = p.id_estadio
    JOIN Grupo g ON g.id_grupo = p.id_grupo
    JOIN Equipo el ON el.id_equipo = p.id_equipo_local
    JOIN Equipo ev ON ev.id_equipo = p.id_equipo_visitante
    WHERE p.id_estadio = @id_estadio
    ORDER BY p.fecha_hora;
END;
GO

CREATE PROCEDURE sp_equipo_mas_costoso_por_pais_anfitrion
AS
BEGIN
    SET NOCOUNT ON;

    WITH equipos_por_pais AS (
        SELECT
            pa.nombre AS pais_anfitrion,
            e.nombre AS equipo,
            e.valor_total_equipo,
            ROW_NUMBER() OVER (
                PARTITION BY pa.id_pais_anfitrion
                ORDER BY e.valor_total_equipo DESC, e.nombre
            ) AS fila
        FROM PaisAnfitrion pa
        JOIN Ciudad ci ON ci.id_pais_anfitrion = pa.id_pais_anfitrion
        JOIN Estadio es ON es.id_ciudad = ci.id_ciudad
        JOIN Partido p ON p.id_estadio = es.id_estadio
        JOIN Equipo e ON e.id_equipo IN (p.id_equipo_local, p.id_equipo_visitante)
    )
    SELECT pais_anfitrion, equipo, valor_total_equipo
    FROM equipos_por_pais
    WHERE fila = 1
    ORDER BY pais_anfitrion;
END;
GO

CREATE PROCEDURE sp_jugadores_menores_21
AS
BEGIN
    SET NOCOUNT ON;

    SELECT
        e.nombre AS equipo,
        COUNT(*) AS cantidad_jugadores_menores_21
    FROM Jugador j
    JOIN Equipo e ON e.id_equipo = j.id_equipo
    WHERE dbo.f_calcular_edad_jugador(j.fecha_nacimiento) < 21
    GROUP BY e.nombre
    ORDER BY cantidad_jugadores_menores_21 DESC, e.nombre;
END;
GO

-- =====================================================
-- TRIGGER
-- =====================================================

CREATE TRIGGER trg_update_valor_equipo
ON Jugador
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;

    WITH equipos_afectados AS (
        SELECT id_equipo FROM inserted
        UNION
        SELECT id_equipo FROM deleted
    )
    UPDATE e
    SET valor_total_equipo = ISNULL((
        SELECT SUM(j.valor_mercado)
        FROM Jugador j
        WHERE j.id_equipo = e.id_equipo
    ), 0)
    FROM Equipo e
    JOIN equipos_afectados ea ON ea.id_equipo = e.id_equipo;
END;
GO
