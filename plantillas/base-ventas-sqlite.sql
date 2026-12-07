-- Base de práctica ficticia · Normateo · Curso "SQL práctico para analizar ventas con SQLite"
-- Ejecutá este archivo con: sqlite3 ventas_practica.db < base-ventas-sqlite.sql

DROP TABLE IF EXISTS ventas;
DROP TABLE IF EXISTS productos;

CREATE TABLE productos (
  id INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL,
  categoria TEXT NOT NULL,
  precio_unitario INTEGER NOT NULL
);

CREATE TABLE ventas (
  id INTEGER PRIMARY KEY,
  codigo_pedido TEXT NOT NULL,
  fecha TEXT NOT NULL,
  cliente TEXT NOT NULL,
  producto_id INTEGER NOT NULL REFERENCES productos(id),
  cantidad INTEGER NOT NULL,
  estado TEXT NOT NULL
);

INSERT INTO productos(id, nombre, categoria, precio_unitario) VALUES
  (1, 'Cuaderno A5', 'Papelería', 3200),
  (2, 'Lapicera gel azul', 'Escritura', 950),
  (3, 'Carpeta escolar', 'Papelería', 2100),
  (4, 'Resaltador pastel', 'Escritura', 1400),
  (5, 'Agenda anual', 'Organización', 6800);

INSERT INTO ventas(id, codigo_pedido, fecha, cliente, producto_id, cantidad, estado) VALUES
  (1, 'PED-101', '2026-11-01', 'Lucía P.', 1, 2, 'pagado'),
  (2, 'PED-102', '2026-11-02', 'Martín G.', 2, 4, 'pagado'),
  (3, 'PED-103', '2026-11-03', 'Lucía P.', 5, 1, 'pagado'),
  (4, 'PED-104', '2026-11-04', 'Sofía R.', 3, 2, 'cancelado'),
  (5, 'PED-105', '2026-11-05', 'Martín G.', 1, 1, 'pagado'),
  (6, 'PED-105', '2026-11-05', 'Martín G.', 1, 1, 'pagado'),
  (7, 'PED-106', '2026-11-06', 'Carla M.', 4, 3, 'pagado');

-- 1) Ventas pagadas ordenadas por fecha
SELECT codigo_pedido, fecha, cliente
FROM ventas
WHERE estado = 'pagado'
ORDER BY fecha ASC, id ASC;

-- 2) Control de pedidos duplicados antes de informar subtotales
SELECT codigo_pedido, COUNT(*) AS repeticiones
FROM ventas
GROUP BY codigo_pedido
HAVING COUNT(*) > 1;
