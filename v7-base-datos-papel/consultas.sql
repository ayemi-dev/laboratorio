-- Cuatro consultas al fichero del taller. fichas.py las corre una por una.

-- 1. El sello: otra ficha con el id 3. SQLite la rechaza.
INSERT INTO piezas VALUES (3, 'Motor', 6, 2);

-- 2. SELECT: saca todas las fichas de la caja piezas.
SELECT * FROM piezas;

-- 3. WHERE: solo las fichas con menos de 10 piezas.
SELECT nombre FROM piezas WHERE cantidad < 10;

-- 4. JOIN: une cada pieza con la ficha de su cajón.
SELECT nombre, color FROM piezas JOIN cajones ON piezas.cajon = cajones.id;
