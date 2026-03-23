USE Mundial2026;
GO

-- =====================================================
-- CIUDADES
-- =====================================================
-- Asume PaisAnfitrion IDs: México=1, USA=2, Canadá=3

INSERT INTO Ciudad (nombre, id_pais_anfitrion) VALUES
('Ciudad de México', 1),
('Guadalajara', 1),
('Monterrey', 1),
('New York', 2),
('Los Angeles', 2),
('Miami', 2),
('Toronto', 3),
('Vancouver', 3);
GO

-- =====================================================
-- ESTADIOS
-- =====================================================
-- Asume Ciudad IDs secuenciales desde 1

INSERT INTO Estadio (nombre, capacidad, id_ciudad) VALUES
('Estadio Azteca', 87523, 1),
('Estadio Akron', 48071, 2),
('Estadio BBVA', 53500, 3),
('MetLife Stadium', 82500, 4),
('SoFi Stadium', 70240, 5),
('Hard Rock Stadium', 64767, 6),
('BMO Field', 30000, 7),
('BC Place', 54500, 8);
GO

-- =====================================================
-- EQUIPOS
-- =====================================================
-- Asume Confederacion IDs: UEFA=1, CONMEBOL=2, CONCACAF=3, CAF=4, AFC=5, OFC=6

INSERT INTO Equipo (nombre, pais, id_confederacion, valor_total_equipo) VALUES
('México', 'México', 3, 0),       -- ID 1
('Argentina', 'Argentina', 2, 0), -- ID 2
('Francia', 'Francia', 1, 0),     -- ID 3
('Japón', 'Japón', 5, 0),         -- ID 4
('Brasil', 'Brasil', 2, 0),       -- ID 5
('Alemania', 'Alemania', 1, 0),   -- ID 6
('Estados Unidos', 'Estados Unidos', 3, 0), -- ID 7
('Marruecos', 'Marruecos', 4, 0); -- ID 8
GO

-- =====================================================
-- DIRECTORES TÉCNICOS
-- =====================================================

INSERT INTO DirectorTecnico (nombre, nacionalidad, fecha_nacimiento, id_equipo) VALUES
('Jaime Lozano', 'Mexicana', '1978-09-29', 1),
('Lionel Scaloni', 'Argentina', '1978-05-16', 2),
('Didier Deschamps', 'Francesa', '1968-10-15', 3),
('Hajime Moriyasu', 'Japonesa', '1968-08-23', 4),
('Dorival Júnior', 'Brasileña', '1962-04-25', 5),
('Julian Nagelsmann', 'Alemana', '1987-07-23', 6),
('Gregg Berhalter', 'Estadounidense', '1973-08-01', 7),
('Walid Regragui', 'Marroquí', '1975-09-23', 8);
GO

-- =====================================================
-- JUGADORES (Muestreo)
-- =====================================================

-- México (ID 1)
INSERT INTO Jugador (nombre, fecha_nacimiento, posicion, peso, estatura, valor_mercado, id_equipo) VALUES
('Santiago Giménez', '2001-04-18', 'Delantero', 75.0, 1.83, 40000000.00, 1),
('Edson Álvarez', '1997-10-24', 'Mediocampista', 73.0, 1.87, 35000000.00, 1),
('Guillermo Ochoa', '1985-07-13', 'Portero', 78.0, 1.85, 1500000.00, 1);

-- Argentina (ID 2)
INSERT INTO Jugador (nombre, fecha_nacimiento, posicion, peso, estatura, valor_mercado, id_equipo) VALUES
('Lionel Messi', '1987-06-24', 'Delantero', 72.0, 1.70, 30000000.00, 2),
('Julián Álvarez', '2000-01-31', 'Delantero', 71.0, 1.70, 90000000.00, 2),
('Enzo Fernández', '2001-01-17', 'Mediocampista', 77.0, 1.78, 80000000.00, 2);

-- Francia (ID 3)
INSERT INTO Jugador (nombre, fecha_nacimiento, posicion, peso, estatura, valor_mercado, id_equipo) VALUES
('Kylian Mbappé', '1998-12-20', 'Delantero', 73.0, 1.78, 180000000.00, 3),
('Antoine Griezmann', '1991-03-21', 'Mediocampista', 73.0, 1.76, 25000000.00, 3);

-- Japón (ID 4)
INSERT INTO Jugador (nombre, fecha_nacimiento, posicion, peso, estatura, valor_mercado, id_equipo) VALUES
('Kaoru Mitoma', '1997-05-20', 'Mediocampista', 73.0, 1.78, 50000000.00, 4),
('Takefusa Kubo', '2001-06-04', 'Mediocampista', 67.0, 1.73, 60000000.00, 4);

-- Brasil (ID 5)
INSERT INTO Jugador (nombre, fecha_nacimiento, posicion, peso, estatura, valor_mercado, id_equipo) VALUES
('Vinícius Júnior', '2000-07-12', 'Delantero', 73.0, 1.76, 150000000.00, 5),
('Rodrygo', '2001-01-09', 'Delantero', 64.0, 1.74, 100000000.00, 5);

-- =====================================================
-- EQUIPOS EN GRUPOS
-- =====================================================
-- Grupo A (ID 1)
INSERT INTO Equipo_Grupo (id_equipo, id_grupo) VALUES
(1, 1), -- México
(2, 1), -- Argentina
(3, 1), -- Francia
(4, 1); -- Japón

-- Grupo B (ID 2)
INSERT INTO Equipo_Grupo (id_equipo, id_grupo) VALUES
(5, 2), -- Brasil
(6, 2), -- Alemania
(7, 2), -- USA
(8, 2); -- Marruecos
GO

-- =====================================================
-- PARTIDOS
-- =====================================================

-- México vs Argentina en Estadio Azteca (ID 1) - Grupo A
INSERT INTO Partido (fecha_hora, id_estadio, id_grupo, id_equipo_local, id_equipo_visitante, goles_local, goles_visitante) VALUES
('2026-06-11 12:00:00', 1, 1, 1, 2, 0, 0);

-- Francia vs Japón en Estadio Akron (ID 2) - Grupo A
INSERT INTO Partido (fecha_hora, id_estadio, id_grupo, id_equipo_local, id_equipo_visitante, goles_local, goles_visitante) VALUES
('2026-06-11 15:00:00', 2, 1, 3, 4, 0, 0);

-- Brasil vs Alemania en MetLife (ID 4) - Grupo B
INSERT INTO Partido (fecha_hora, id_estadio, id_grupo, id_equipo_local, id_equipo_visitante, goles_local, goles_visitante) VALUES
('2026-06-12 13:00:00', 4, 2, 5, 6, 0, 0);

-- USA vs Marruecos en SoFi (ID 5) - Grupo B
INSERT INTO Partido (fecha_hora, id_estadio, id_grupo, id_equipo_local, id_equipo_visitante, goles_local, goles_visitante) VALUES
('2026-06-12 16:00:00', 5, 2, 7, 8, 0, 0);
GO
