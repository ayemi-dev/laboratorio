-- El fichero del taller: dos cajas de fichas (dos tablas).
-- Cada fila es una ficha; la llave primaria (id) es el sello: no hay dos fichas con el mismo.

CREATE TABLE cajones (
  id INTEGER PRIMARY KEY,
  color TEXT
);

CREATE TABLE piezas (
  id INTEGER PRIMARY KEY,
  nombre TEXT,
  cantidad INTEGER,
  cajon INTEGER
);

INSERT INTO cajones VALUES (1, 'Rojo');
INSERT INTO cajones VALUES (2, 'Azul');

INSERT INTO piezas VALUES (1, 'LED', 40, 1);
INSERT INTO piezas VALUES (2, 'Resistencia', 120, 1);
INSERT INTO piezas VALUES (3, 'Servo', 4, 2);
INSERT INTO piezas VALUES (4, 'Botón', 25, 1);
INSERT INTO piezas VALUES (5, 'ESP32', 2, 2);
