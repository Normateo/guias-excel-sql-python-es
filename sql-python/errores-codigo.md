# 32 Errores Críticos de SQL y Python en Reportes de Negocio

> Ejecuta consultas SQL y scripts Python en el navegador (gratis, sin instalar nada): [Laboratorio SQL](https://normateo.com/recursos/sql/?utm_source=github&utm_medium=oss&utm_campaign=guias-es) · [Laboratorio Python](https://normateo.com/recursos/python/?utm_source=github&utm_medium=oss&utm_campaign=guias-es)

## [SQL] Cómo corregir el error de GROUP BY con columnas no agregadas en SQL

En SQL estándar (PostgreSQL, SQL Server, MySQL estricto), toda columna del SELECT que no esté dentro de SUM, COUNT, AVG, MIN o MAX debe figurar en el GROUP BY.

**Código con error:**
```sql
SELECT cliente_id, pais, SUM(total)
FROM ventas
GROUP BY cliente_id;
```

**Solución verificada:**
```sql
SELECT cliente_id, pais, SUM(total) AS facturacion
FROM ventas
WHERE estado = 'pagado'
GROUP BY cliente_id, pais;
```

- **Por qué funciona:** Incluir cada dimensión no agregada (pais) en GROUP BY garantiza un resultado determinista y portable en cualquier motor SQL.
- **Trampa habitual:** En SQLite a veces no lanza error y devuelve un valor arbitrario silencioso: incluye siempre todas las columnas no agregadas en GROUP BY.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-group-by-columna-no-agregada/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Por qué un JOIN duplica la facturación en SQL y cómo evitarlo

Unir una tabla de pedidos con otra de ítems o pagos que tiene múltiples filas por pedido multiplica el importe del encabezado tantas veces como filas coincidan.

**Código con error:**
```sql
SELECT p.pais, SUM(p.total) AS ventas
FROM pedidos p
JOIN pagos pg ON pg.pedido_id = p.id
GROUP BY p.pais;
```

**Solución verificada:**
```sql
WITH pagos_ok AS (
  SELECT pedido_id, SUM(monto) AS cobrado
  FROM pagos WHERE estado = 'aprobado'
  GROUP BY pedido_id
)
SELECT p.pais, SUM(p.total) AS ventas, SUM(po.cobrado) AS cobrado
FROM pedidos p
LEFT JOIN pagos_ok po ON po.pedido_id = p.id
GROUP BY p.pais;
```

- **Por qué funciona:** Pre-agregar la tabla secundaria en un CTE a granularidad 1:1 por pedido_id antes del JOIN elimina la multiplicación silenciosa de ventas.
- **Trampa habitual:** Verifica siempre COUNT(*) vs COUNT(DISTINCT p.id) tras cualquier JOIN: si difieren, estás multiplicando filas.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-join-duplica-ventas/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Por qué WHERE columna = NULL o != 'x' ignora filas en SQL

En SQL, NULL representa valor desconocido y cualquier comparación con = o != devuelve UNKNOWN (nunca TRUE), excluyendo filas inesperadamente.

**Código con error:**
```sql
SELECT * FROM clientes
WHERE telefono != 'sin_dato';
```

**Solución verificada:**
```sql
SELECT * FROM clientes
WHERE telefono IS NULL
   OR telefono <> 'sin_dato';
```

- **Por qué funciona:** Usa IS NULL / IS NOT NULL (o COALESCE(telefono, '') <> 'sin_dato') para manejar valores nulos sin perder registros válidos.
- **Trampa habitual:** Al filtrar estados negativos (WHERE estado <> 'cancelado'), revisa siempre si existen filas con estado NULL.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-null-en-where-no-funciona/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Cómo evitar Division by zero al calcular tasas y márgenes en SQL

Dividir ingresos entre visitas o margen entre ventas cuando el denominador es 0 aborta toda la consulta en PostgreSQL/SQL Server o devuelve NULL sin control.

**Código con error:**
```sql
SELECT campana, clics * 100.0 / impresiones AS ctr
FROM anuncios;
```

**Solución verificada:**
```sql
SELECT campana,
       ROUND(COALESCE(clics * 100.0 / NULLIF(impresiones, 0), 0), 2) AS ctr
FROM anuncios;
```

- **Por qué funciona:** Envolver el denominador con NULLIF(impresiones, 0) convierte el cero en NULL de forma segura, y COALESCE fija 0 para el reporte.
- **Trampa habitual:** Multiplica por 100.0 (con decimal) antes de dividir para evitar la división entera que trunca 15/300 a 0 en SQLite y PostgreSQL.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-division-por-cero/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Cómo resolver «ambiguous column name» en consultas con JOIN

El error de columna ambigua ocurre cuando dos tablas unidas comparten el mismo nombre de campo (id, created_at, estado) y lo escribes sin prefijo de alias.

**Código con error:**
```sql
SELECT id, estado, total
FROM pedidos p
JOIN clientes c ON p.cliente_id = c.id;
```

**Solución verificada:**
```sql
SELECT p.id AS pedido_id, p.estado, c.pais, p.total
FROM pedidos p
JOIN clientes c ON p.cliente_id = c.id;
```

- **Por qué funciona:** Calificar cada columna con su alias de tabla (p.id, c.pais) y usar AS descriptivos resuelve la ambigüedad y evita sobrescribir encabezados al exportar.
- **Trampa habitual:** Incluye alias claros incluso en WHERE y ORDER BY (ORDER BY p.created_at DESC) desde el primer borrador.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-columna-ambigua-join/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Cuándo usar WHERE vs HAVING en SQL sin errores de agregación

Usar SUM() o COUNT() dentro de WHERE lanza error porque WHERE filtra filas antes de agrupar; los filtros sobre resultados agregados siempre van en HAVING.

**Código con error:**
```sql
SELECT sku, COUNT(*) AS n
FROM ventas
WHERE COUNT(*) > 1
GROUP BY sku;
```

**Solución verificada:**
```sql
SELECT sku, COUNT(*) AS n
FROM ventas
WHERE estado = 'pagado'
GROUP BY sku
HAVING COUNT(*) > 1;
```

- **Por qué funciona:** Filtra primero filas individuales en WHERE (más rápido y menos memoria) y aplica la condición agregada en HAVING después del GROUP BY.
- **Trampa habitual:** Mover filtros de fecha o estado desde HAVING hacia WHERE acelera drásticamente consultas sobre millones de filas.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-having-vs-where/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Por qué un WHERE sobre la tabla derecha convierte tu LEFT JOIN en INNER JOIN

Si haces LEFT JOIN para conservar clientes sin compras, pero pones una condición sobre la tabla derecha en el WHERE, eliminas todas las filas donde no hubo coincidencia (NULL).

**Código con error:**
```sql
SELECT c.id, COUNT(v.id) AS compras
FROM clientes c
LEFT JOIN ventas v ON v.cliente_id = c.id
WHERE v.estado = 'pagado'
GROUP BY c.id;
```

**Solución verificada:**
```sql
SELECT c.id, COUNT(v.id) AS compras
FROM clientes c
LEFT JOIN ventas v
  ON v.cliente_id = c.id AND v.estado = 'pagado'
GROUP BY c.id;
```

- **Por qué funciona:** Mover la condición v.estado = 'pagado' dentro de la cláusula ON preserva a los clientes con 0 compras en el reporte.
- **Trampa habitual:** Cuenta siempre COUNT(v.id) y nunca COUNT(*) en un LEFT JOIN, o los clientes sin compras aparecerán con 1 en lugar de 0.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-left-join-se-vuelve-inner/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Cómo contar clientes únicos sin inflar cifras con COUNT(*)

COUNT(*) cuenta filas (pedidos o ítems), no personas; si un cliente compró 4 veces en el mes, COUNT(*) lo cuenta 4 veces.

**Código con error:**
```sql
SELECT pais, COUNT(*) AS clientes
FROM ventas
GROUP BY pais;
```

**Solución verificada:**
```sql
SELECT pais,
       COUNT(*) AS pedidos,
       COUNT(DISTINCT cliente_id) AS clientes_unicos
FROM ventas
WHERE estado = 'pagado'
GROUP BY pais;
```

- **Por qué funciona:** Separar pedidos (COUNT(*)) de clientes únicos (COUNT(DISTINCT cliente_id)) te permite además calcular la frecuencia real de recompra.
- **Trampa habitual:** Nunca sumes conteos únicos mensuales para obtener únicos anuales: un mismo cliente puede repetir en varios meses.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-count-distinct-mal-calculado/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Cómo corregir «subquery returns more than 1 row» en SQL

Comparar un campo con `= (SELECT ...)` falla apenas la subconsulta devuelve dos o más resultados.

**Código con error:**
```sql
SELECT * FROM pedidos
WHERE cliente_id = (SELECT id FROM clientes WHERE pais = 'MX');
```

**Solución verificada:**
```sql
SELECT p.* FROM pedidos p
WHERE EXISTS (
  SELECT 1 FROM clientes c
  WHERE c.id = p.cliente_id AND c.pais = 'MX'
);
```

- **Por qué funciona:** Reemplazar `=` por `IN` o, mejor aún, `EXISTS` (o un `JOIN` limpio) resuelve múltiples coincidencias con mejor rendimiento y sin trampas de NULL.
- **Trampa habitual:** Evita `NOT IN (SELECT ...)` si la subconsulta puede traer un NULL: devuelve 0 filas; usa siempre `NOT EXISTS`.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-subconsulta-varias-filas/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Por qué SUM() devuelve NULL cuando no hay filas y cómo fijar 0

Cuando un filtro no encuentra ventas en un período, SUM() devuelve NULL, y cualquier resta posterior (ingresos - gastos) también se vuelve NULL.

**Código con error:**
```sql
SELECT SUM(total) - 500 AS neto
FROM ventas WHERE dia = '2026-12-06';
```

**Solución verificada:**
```sql
SELECT COALESCE(SUM(total), 0) - 500 AS neto
FROM ventas WHERE dia = '2026-12-06';
```

- **Por qué funciona:** Aplicar COALESCE(SUM(total), 0) asegura que los días sin ventas reporten 0 y no rompan balances ni alertas automáticas.
- **Trampa habitual:** Aplica COALESCE fuera de SUM (COALESCE(SUM(x), 0)), no solo dentro, para cubrir también el caso de cero filas.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-sum-devuelve-null/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Cómo auditar filas duplicadas en SQL antes de cerrar un reporte

Las importaciones repetidas de CSV o webhooks reintentados suelen duplicar ventas idénticas si la tabla carece de restricción UNIQUE.

**Código con error:**
```sql
SELECT SUM(total) FROM ventas;
```

**Solución verificada:**
```sql
SELECT pedido_externo, COUNT(*) AS repeticiones, SUM(total) AS suma_bruta
FROM ventas
GROUP BY pedido_externo
HAVING COUNT(*) > 1;
```

- **Por qué funciona:** Correr una auditoría previa con GROUP BY + HAVING COUNT(*) > 1 localiza cada registro duplicado antes de publicar cifras a finanzas.
- **Trampa habitual:** Para deduplicar conservando la versión más reciente usa ROW_NUMBER() OVER (PARTITION BY pedido_externo ORDER BY updated_at DESC) = 1.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-duplicados-sin-clave-unica/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Por qué las fechas DD/MM/YYYY ordenan mal en SQL y cómo usar ISO-8601

Ordenar texto en formato `05/12/2026` agrupa todos los días «05» de todos los meses juntos en vez de ordenar cronológicamente.

**Código con error:**
```sql
SELECT * FROM ventas ORDER BY fecha_dmy DESC;
```

**Solución verificada:**
```sql
SELECT * FROM ventas
ORDER BY substr(fecha_dmy,7,4) || '-' || substr(fecha_dmy,4,2) || '-' || substr(fecha_dmy,1,2) DESC;
```

- **Por qué funciona:** Almacenar fechas en formato ISO-8601 (`YYYY-MM-DD`) garantiza que el orden alfabético coincida exactamente con el cronológico y habilita índices eficientes.
- **Trampa habitual:** Normaliza cualquier fecha entrante a YYYY-MM-DD en el paso de carga (ETL) para simplificar todas tus consultas futuras.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-fechas-texto-orden-incorrecto/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Cómo usar CASE WHEN para segmentar clientes sin huecos ni NULL

Omitir la cláusula ELSE o escribir los umbrales en el orden equivocado deja filas en NULL o clasifica tickets altos en el segmento bajo.

**Código con error:**
```sql
SELECT id,
  CASE WHEN total > 10 THEN 'Medio'
       WHEN total > 100 THEN 'Alto' END AS tier
FROM ventas;
```

**Solución verificada:**
```sql
SELECT id,
  CASE WHEN total >= 100 THEN 'Alto'
       WHEN total >= 10 THEN 'Medio'
       ELSE 'Inicial' END AS tier
FROM ventas;
```

- **Por qué funciona:** CASE WHEN se detiene en la primera condición verdadera: ordena siempre de mayor a menor (o rangos excluyentes) y cierra con ELSE.
- **Trampa habitual:** Revisa que ninguna fila caiga inesperadamente en ELSE agrupando luego por tier con COUNT(*).
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-case-when-sin-else/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Por qué 3 / 4 devuelve 0 en SQLite y PostgreSQL

Dividir dos columnas INTEGER ejecuta división entera y descarta todos los decimales (3/4 = 0), arruinando tasas de conversión.

**Código con error:**
```sql
SELECT aprobados / intentos AS tasa FROM examenes;
```

**Solución verificada:**
```sql
SELECT ROUND(CAST(aprobados AS REAL) / NULLIF(intentos, 0), 4) AS tasa
FROM examenes;
```

- **Por qué funciona:** Convertir el numerador a REAL/NUMERIC (o multiplicar por 1.0) fuerza aritmética decimal exacta antes de dividir.
- **Trampa habitual:** Valida siempre con un caso pequeño conocido (3 de 4 = 0.75) al construir métricas de embudo.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-division-entera-truncada/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] UNION vs UNION ALL: por qué pierdes filas o lentitud al combinar tablas

UNION elimina automáticamente filas idénticas ordenando todo el conjunto (más lento y a veces borra dos ventas legítimas del mismo importe); UNION ALL conserva todo.

**Código con error:**
```sql
SELECT dia, monto FROM ventas_mx
UNION
SELECT dia, monto FROM ventas_co;
```

**Solución verificada:**
```sql
SELECT 'MX' AS pais, dia, monto FROM ventas_mx
UNION ALL
SELECT 'CO' AS pais, dia, monto FROM ventas_co;
```

- **Por qué funciona:** Usa UNION ALL cuando unes particiones distintas y agrega una columna literal de origen ('MX', 'CO') para mantener trazabilidad completa.
- **Trampa habitual:** Si dos tablas no tienen exactamente el mismo número y orden de columnas, ambos UNION fallan: lista columnas explícitas, nunca SELECT *.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-union-vs-union-all/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [SQL] Cómo buscar texto sin distinguir mayúsculas ni espacios en SQL

En PostgreSQL LIKE distingue mayúsculas y minúsculas, y los correos o etiquetas con espacios al borde no coinciden en búsquedas exactas.

**Código con error:**
```sql
SELECT * FROM cursos WHERE titulo LIKE '%excel%';
```

**Solución verificada:**
```sql
SELECT * FROM cursos WHERE LOWER(TRIM(titulo)) LIKE '%excel%';
```

- **Por qué funciona:** Normalizar con LOWER(TRIM(columna)) (o ILIKE en PostgreSQL) garantiza coincidencias consistentes sin importar cómo escribió el usuario.
- **Trampa habitual:** Para búsquedas de texto a gran escala sobre miles de documentos, usa índices FTS5 (SQLite) o GIN trigramas (PostgreSQL).
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/sql-like-sensible-mayusculas/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo corregir KeyError al leer JSON o diccionarios en Python

KeyError aparece al acceder con `datos['clave']` a un campo opcional que no vino en esa respuesta de API o fila de archivo.

**Código con error:**
```python
pais = payload['cliente']['pais']
```

**Solución verificada:**
```python
pais = (payload.get('cliente') or {}).get('pais', 'INTL')
```

- **Por qué funciona:** Encadenar `.get()` con valores por defecto seguros evita caídas en producción cuando un proveedor omite campos opcionales.
- **Trampa habitual:** Cuando el campo SÍ es obligatorio para cobrar o validar seguridad, captura KeyError y registra un rechazo explícito en vez de inventar un valor.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-keyerror-diccionario/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo resolver TypeError: 'NoneType' object is not subscriptable

Ocurre al intentar indexar (`obj[0]` o `obj['id']`) una variable que vale `None`, normalmente porque una búsqueda en base de datos o función no devolvió nada.

**Código con error:**
```python
fila = buscar_pedido(id_pedido)
print(fila['total'])
```

**Solución verificada:**
```python
fila = buscar_pedido(id_pedido)
if fila is None:
    raise ValueError(f'Pedido no encontrado: {id_pedido}')
print(fila['total'])
```

- **Por qué funciona:** Comprobar `if fila is None:` antes de indexar convierte un crash oscuro en un manejo de error claro y auditable.
- **Trampa habitual:** Recuerda también que métodos como `lista.sort()` modifican la lista en el sitio y devuelven `None`: no escribas `lista = lista.sort()`.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-typeerror-nonetype-subscriptable/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo evitar json.decoder.JSONDecodeError al consumir APIs en Python

JSONDecodeError aparece cuando intentas ejecutar `res.json()` sobre una respuesta vacía (204), una página HTML de error (502/404) o un archivo corrupto.

**Código con error:**
```python
data = response.json()
```

**Solución verificada:**
```python
if not response.ok:
    raise RuntimeError(f'HTTP {response.status_code}')
try:
    data = response.json()
except ValueError as err:
    raise RuntimeError('Respuesta no es JSON válido') from err
```

- **Por qué funciona:** Validar el código HTTP antes de parsear y capturar ValueError/JSONDecodeError impide que un fallo temporal del servidor tumbe todo el proceso.
- **Trampa habitual:** Al leer archivos JSON locales en Windows, especifica siempre `encoding='utf-8-sig'` si pueden traer BOM.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-jsondecodeerror-api/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo corregir UnicodeDecodeError al abrir archivos CSV en Python

Excel en español suele exportar CSV en `latin-1` (`cp1252`) o `utf-8` con BOM; abrirlos sin indicar codificación falla al encontrar tildes o la letra `ñ`.

**Código con error:**
```python
with open('ventas.csv') as f:
    filas = list(csv.DictReader(f))
```

**Solución verificada:**
```python
for enc in ('utf-8-sig', 'cp1252'):
    try:
        with open('ventas.csv', encoding=enc, newline='') as f:
            filas = list(csv.DictReader(f))
        break
    except UnicodeDecodeError:
        continue
```

- **Por qué funciona:** Intentar primero `utf-8-sig` (que además limpia el BOM de Excel) y caer a `cp1252` lee sin fallos CSV de cualquier país hispanohablante.
- **Trampa habitual:** Usa siempre `newline=''` al abrir archivos para el módulo `csv` en Windows para evitar líneas en blanco duplicadas.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-unicodedecodeerror-csv/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Por qué 0.1 + 0.2 != 0.3 en Python y cómo calcular dinero con Decimal

Los números binarios `float` acumulan errores de redondeo (0.1 + 0.2 = 0.30000000000000004) que hacen fallar conciliaciones de facturas al centavo.

**Código con error:**
```python
total = 0.1 + 0.2
assert total == 0.3  # Falla
```

**Solución verificada:**
```python
from decimal import Decimal, ROUND_HALF_UP
total = (Decimal('0.10') + Decimal('0.20')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
assert total == Decimal('0.30')
```

- **Por qué funciona:** Construir `Decimal` desde texto (`Decimal('19.90')`, nunca desde `float`) garantiza exactitud contable al centavo en cualquier moneda.
- **Trampa habitual:** Al leer precios desde CSV o JSON de pasarelas, pasa el texto crudo directo a `Decimal(str(valor))`.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-float-dinero-precision/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo convertir importes con coma decimal ("1.250,50") sin ValueError

`float('1.250,50')` lanza ValueError en Python porque espera punto decimal y sin separadores de miles.

**Código con error:**
```python
importe = float('1.250,50')
```

**Solución verificada:**
```python
from decimal import Decimal
limpio = '1.250,50'.replace('.', '').replace(',', '.')
importe = Decimal(limpio)
```

- **Por qué funciona:** Normalizar separadores de miles y coma decimal antes de convertir a `Decimal` evita errores al procesar exportaciones bancarias de Latinoamérica y España.
- **Trampa habitual:** Detecta si el formato es `1,250.50` (MX/US) o `1.250,50` (ES/AR/CO/CL) comparando la última posición de punto y coma.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-valueerror-float-coma/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo corregir IndexError: list index out of range en Python

IndexError aparece al pedir `items[0]` de una lista vacía o iterar hasta `len(items)` con índice desplazado.

**Código con error:**
```python
primero = resultados[0]
```

**Solución verificada:**
```python
primero = resultados[0] if resultados else None
```

- **Por qué funciona:** Validar si la lista tiene elementos (o iterar directamente con `for item in resultados:`) elimina el 95 % de los IndexError.
- **Trampa habitual:** Cuando dividas texto con `linea.split(',')`, verifica `len(partes) >= esperado` antes de acceder por índice.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-indexerror-lista/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo evitar ZeroDivisionError al calcular tasas y promedios en Python

Dividir por `len(lista)` o por `visitas` cuando el conjunto filtrado está vacío detiene el script con ZeroDivisionError.

**Código con error:**
```python
promedio = sum(montos) / len(montos)
```

**Solución verificada:**
```python
promedio = sum(montos) / len(montos) if montos else 0.0
```

- **Por qué funciona:** Comprobar el denominador con una expresión condicional o una función auxiliar `safe_div(a, b)` mantiene el pipeline estable.
- **Trampa habitual:** Registra en el reporte cuántos elementos entraron en el promedio (`n=0`) para no confundir falta de datos con un cero real.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-zerodivisionerror-promedio/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo leer CSV separados por punto y coma (;) en Python sin juntar columnas

Excel en español exporta CSV separados por `;`, pero `csv.DictReader` usa `,` por defecto y mete toda la fila en una sola clave.

**Código con error:**
```python
reader = csv.DictReader(f)
```

**Solución verificada:**
```python
muestra = f.read(2048); f.seek(0)
delimiter = ';' if muestra.count(';') > muestra.count(',') else ','
reader = csv.DictReader(f, delimiter=delimiter)
```

- **Por qué funciona:** Autodetectar el delimitador en los primeros 2 KB permite que tu script procese sin cambios CSV generados en México, España o Latinoamérica.
- **Trampa habitual:** Asegura también `row = {k.strip(): (v or '').strip() for k, v in row.items()}` para limpiar espacios en encabezados.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-csv-delimitador-punto-y-coma/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo solucionar TypeError: can only concatenate str (not "int") to str

Concatenar texto y números con `+` falla en Python porque no convierte números a texto implícitamente.

**Código con error:**
```python
mensaje = 'Total: ' + total
```

**Solución verificada:**
```python
mensaje = f'Total: USD {total:.2f}'
```

- **Por qué funciona:** Las f-strings (`f'...'`) formatean números, decimales y fechas de forma más rápida, legible y segura que concatenar con `+`.
- **Trampa habitual:** Al leer números con `input()` o desde CSV, recuerda el caso inverso: llegan como `str` y debes convertirlos antes de sumar.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-typeerror-str-int/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo corregir AttributeError: 'NoneType' object has no attribute 'strip'

Ocurre al llamar `.strip()` o `.lower()` sobre un valor faltante (`None`) de una base de datos o JSON.

**Código con error:**
```python
correo = registro['email'].strip().lower()
```

**Solución verificada:**
```python
correo = str(registro.get('email') or '').strip().lower()
```

- **Por qué funciona:** Normalizar con `(valor or '')` antes de aplicar métodos de cadena evita caídas inesperadas ante celdas vacías.
- **Trampa habitual:** Después de normalizar, valida que `correo` no quede vacío antes de guardarlo o usarlo como clave.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-attributeerror-none-strip/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo evitar FileNotFoundError usando pathlib en Python

Las rutas relativas dependen de la carpeta desde donde lanzas la terminal; usar `pathlib.Path(__file__).resolve().parent` fija la raíz real del script.

**Código con error:**
```python
open('datos/ventas.csv')
```

**Solución verificada:**
```python
from pathlib import Path
BASE = Path(__file__).resolve().parent
ruta = BASE / 'datos' / 'ventas.csv'
```

- **Por qué funciona:** `pathlib.Path` funciona igual en Windows, macOS y Linux y elimina errores por barras invertidas (`\`) o directorios de trabajo distintos.
- **Trampa habitual:** Comprueba `ruta.exists()` con un mensaje claro indicando la ruta absoluta buscada.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-filenotfounderror-ruta/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Por qué una lista como argumento por defecto acumula datos entre llamadas

Escribir `def agregar(x, lista=[]):` crea una sola lista compartida en memoria que conserva elementos de llamadas anteriores.

**Código con error:**
```python
def agregar(item, carrito=[]):
    carrito.append(item)
    return carrito
```

**Solución verificada:**
```python
def agregar(item, carrito=None):
    if carrito is None:
        carrito = []
    carrito.append(item)
    return carrito
```

- **Por qué funciona:** Usar `None` como valor por defecto y crear la lista dentro de la función garantiza aislamiento total entre pedidos o usuarios.
- **Trampa habitual:** La misma regla aplica para diccionarios (`{}`) y conjuntos (`set()`): nunca los pongas como valor por defecto en `def`.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-mutable-default-argument/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo corregir RuntimeError: dictionary changed size during iteration

Borrar o insertar claves en un diccionario mientras lo recorres con `for k in d:` lanza RuntimeError.

**Código con error:**
```python
for k, v in precios.items():
    if v <= 0:
        del precios[k]
```

**Solución verificada:**
```python
precios = {k: v for k, v in precios.items() if v > 0}
```

- **Por qué funciona:** Construir un nuevo diccionario con comprensión (o iterar sobre `list(precios.keys())`) es más limpio, seguro y rápido.
- **Trampa habitual:** Lo mismo vale al eliminar elementos de una lista mientras iteras sobre ella: crea una lista filtrada nueva.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-dict-changed-size/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo depurar NameError: name '...' is not defined en Python

NameError ocurre por un error tipográfico, olvidar importar un módulo o usar una variable creada solo dentro de una rama `if` que no se ejecutó.

**Código con error:**
```python
if descuento > 0:
    total_final = precio * (1 - descuento)
print(total_final)
```

**Solución verificada:**
```python
total_final = precio
if descuento > 0:
    total_final = precio * (1 - descuento)
print(total_final)
```

- **Por qué funciona:** Inicializar las variables antes de condicionales y verificar imports al comienzo del archivo elimina NameError en ejecución.
- **Trampa habitual:** En funciones, distingue entre variables locales y parámetros recibidos para evitar dependencias globales ocultas.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-nameerror-variable/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## [Python] Cómo resolver IndentationError y mezcla de tabs y espacios en Python

Python define bloques mediante sangría: mezclar tabuladores con espacios o desalinear una línea dentro de `if`/`for` impide ejecutar el archivo.

**Código con error:**
```python
for x in ventas:
  total += x
	print(total)
```

**Solución verificada:**
```python
for x in ventas:
    total += x
    print(total)
```

- **Por qué funciona:** Usa siempre 4 espacios por nivel (PEP 8) y configura tu editor para insertar espacios al pulsar Tab.
- **Trampa habitual:** Ejecuta `python -m py_compile archivo.py` para detectar errores de sintaxis o sangría antes de correr el script sobre datos reales.
- **Ver caso completo:** https://normateo.com/recursos/sql/errores-codigo/python-indentationerror-bloques/?utm_source=github&utm_medium=oss&utm_campaign=guias-es
