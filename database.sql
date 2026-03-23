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
    siglas VARCHAR(10) NOT NULL
);

CREATE TABLE PaisAnfitrion (
    id_pais_anfitrion INT IDENTITY(1,1) PRIMARY KEY,
    nombre VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE Grupo (
    id_grupo INT IDENTITY(1,1) PRIMARY KEY,
    nombre_grupo CHAR(1) NOT NULL CHECK (nombre_grupo IN ('A','B','C','D','E','F','G','H','I','J','K','L'))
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

-- =====================================================
-- INSERTS
-- =====================================================

INSERT INTO Usuario (nombre_usuario, contrasena_hash, tipo_usuario)
VALUES ('admin','8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918','Administrador');

INSERT INTO Confederacion (nombre, siglas) VALUES
('UEFA','UEFA'),
('CONMEBOL','CONMEBOL'),
('CONCACAF','CONCACAF');

INSERT INTO PaisAnfitrion (nombre) VALUES
('México'),('Estados Unidos'),('Canadá');

INSERT INTO Grupo (nombre_grupo) VALUES
('A'),('B'),('C'),('D');

-- =====================================================
-- VISTAS
-- =====================================================

CREATE VIEW vw_jugadores_completo AS
SELECT j.*, e.nombre AS equipo, c.nombre AS confederacion
FROM Jugador j
JOIN Equipo e ON j.id_equipo = e.id_equipo
JOIN Confederacion c ON e.id_confederacion = c.id_confederacion;

-- =====================================================
-- PROCEDIMIENTOS (ADAPTADOS)
-- =====================================================

CREATE PROCEDURE sp_jugador_mas_costoso_por_confederacion
AS
BEGIN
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

-- =====================================================
-- FUNCIÓN
-- =====================================================

CREATE FUNCTION f_calcular_edad_jugador (@fecha DATE)
RETURNS INT
AS
BEGIN
    RETURN DATEDIFF(YEAR, @fecha, GETDATE());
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
    UPDATE Equipo
    SET valor_total_equipo = (
        SELECT ISNULL(SUM(valor_mercado),0)
        FROM Jugador
        WHERE Jugador.id_equipo = Equipo.id_equipo
    );
END;
GO
