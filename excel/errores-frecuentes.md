# Depurador de 28 Errores Frecuentes de Excel y Google Sheets

> Simulador gratuito de fórmulas ES/EN: https://normateo.com/recursos/excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#N/A` · Cómo corregir el error #N/A en BUSCARV y BUSCARX

El error #N/A aparece cuando Excel o Google Sheets no encuentran el valor buscado en la columna de referencia, casi siempre por espacios ocultos, texto guardado como número o un código que no existe en el catálogo.

- **Fórmula con error:** `=BUSCARV(A2;Catalogo!A:C;3;FALSO)`
- **Solución (ES):** `=SI.ERROR(BUSCARX(ESPACIOS(A2);ESPACIOS(Catalogo!$A$2:$A$500);Catalogo!$C$2:$C$500;"SKU faltante");"Revisar código")`
- **Solución (EN):** `=IFERROR(XLOOKUP(TRIM(A2),TRIM(Catalogo!$A$2:$A$500),Catalogo!$C$2:$C$500,"Missing SKU"),"Check code")`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-na-buscarv/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#¡VALOR!` · Cómo corregir el error #¡VALOR! (#VALUE!) en Excel

El error #¡VALOR! surge cuando una operación aritmética intenta sumar, multiplicar o restar una celda que contiene texto, espacios invisibles, símbolos de moneda pegados o un separador decimal distinto al regional.

- **Fórmula con error:** `=B2*C2`
- **Solución (ES):** `=SI.ERROR(VALOR(SUSTITUIR(ESPACIOS(B2);"$";""))*C2;0)`
- **Solución (EN):** `=IFERROR(VALUE(SUBSTITUTE(TRIM(B2),"$",""))*C2,0)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-valor-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#¡REF!` · Cómo reparar el error #¡REF! en Excel y Sheets

El error #¡REF! indica que la fórmula apunta a una fila, columna u hoja que fue eliminada o sobrescrita, o que una fórmula copiada con referencia relativa se salió de los bordes de la hoja.

- **Fórmula con error:** `=SUMA(B2:#¡REF!)`
- **Solución (ES):** `=SUMA(TablaVentas[Importe])`
- **Solución (EN):** `=SUM(TablaVentas[Importe])`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-ref-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#¡DIV/0!` · Cómo evitar el error #¡DIV/0! al calcular márgenes y promedios

El error #¡DIV/0! ocurre al dividir por cero o por una celda vacía, muy habitual al calcular margen sobre ventas, ticket promedio o ROAS en días o productos sin movimientos.

- **Fórmula con error:** `=C2/B2`
- **Solución (ES):** `=SI(B2=0;0;C2/B2)`
- **Solución (EN):** `=IF(B2=0,0,C2/B2)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-div0-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#¿NOMBRE?` · Cómo solucionar el error #¿NOMBRE? (#NAME?) en Excel

El error #¿NOMBRE? aparece cuando Excel no reconoce el nombre de una función (por usar inglés en Excel en español o viceversa), falta cerrar comillas en un texto o escribiste un rango sin dos puntos.

- **Fórmula con error:** `=XLOOKUP(A2,B:B,C:C)`
- **Solución (ES):** `=BUSCARX(A2;B:B;C:C;"No encontrado")`
- **Solución (EN):** `=XLOOKUP(A2,B:B,C:C,"Not found")`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-nombre-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#¡DESBORDAMIENTO!` · Cómo resolver #¡DESBORDAMIENTO! (#SPILL!) en matrices dinámicas

El error #¡DESBORDAMIENTO! ocurre cuando una fórmula matricial moderna (FILTRAR, UNICOS, BUSCARX en rango, ORDENAR) necesita varias celdas vacías debajo o a la derecha y encuentra celdas ocupadas o combinadas.

- **Fórmula con error:** `=UNICOS(A2:A200)`
- **Solución (ES):** `=UNICOS(A2:A200)`
- **Solución (EN):** `=UNIQUE(A2:A200)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-desbordamiento-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#¡NUM!` · Cómo corregir el error #¡NUM! en cálculos financieros y fechas

El error #¡NUM! se dispara cuando una fórmula produce un número imposible matemáticamente (raíz de negativo, TIR sin cambio de signo en flujos o fecha final menor a la inicial en SIFECHA).

- **Fórmula con error:** `=TIR(B2:B6)`
- **Solución (ES):** `=SI.ERROR(TIR(B2:B6;0,1);"Revisar signo inicial")`
- **Solución (EN):** `=IFERROR(IRR(B2:B6,0.1),"Check initial sign")`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-num-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#¡NULO!` · Cómo solucionar el error #¡NULO! (#NULL!) en rangos de Excel

El error #¡NULO! aparece cuando omites los dos puntos (:) o el punto y coma (;) entre dos rangos y dejas un espacio en blanco, que Excel interpreta como operador de intersección.

- **Fórmula con error:** `=SUMA(A2 A10)`
- **Solución (ES):** `=SUMA(A2:A10)`
- **Solución (EN):** `=SUM(A2:A10)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-nulo-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `#¡CALC!` · Cómo resolver el error #¡CALC! en FILTRAR y matrices vacías

El error #¡CALC! aparece cuando la función FILTRAR no encuentra ninguna fila que cumpla los criterios y no definiste el tercer argumento opcional (si_vacío).

- **Fórmula con error:** `=FILTRAR(A2:D50;C2:C50="Urgente")`
- **Solución (ES):** `=FILTRAR(A2:D50;C2:C50="Urgente";"Sin registros")`
- **Solución (EN):** `=FILTER(A2:D50,C2:C50="Urgente","No records")`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/error-calc-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Circular` · Cómo encontrar y eliminar una referencia circular en Excel

Una referencia circular ocurre cuando una celda depende directa o indirectamente de su propio resultado (por ejemplo, incluir la celda del total dentro del rango de SUMA), congelando recálculos.

- **Fórmula con error:** `=SUMA(B2:B10) escrita en B10`
- **Solución (ES):** `=SUMA(B2:B9)`
- **Solución (EN):** `=SUM(B2:B9)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/referencia-circular-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Fechas texto` · Cómo corregir fechas guardadas como texto que no agrupan por mes

Cuando importas CSV de bancos, pasarelas o CRM, muchas fechas llegan como texto («05/12/2026» o formato MM/DD/YYYY), impidiendo ordenar cronológicamente o agrupar por mes en tablas dinámicas.

- **Fórmula con error:** `=MES(A2)`
- **Solución (ES):** `=FECHA(DERECHA(A2;4);EXTRAE(A2;4;2);IZQUIERDA(A2;2))`
- **Solución (EN):** `=DATE(RIGHT(A2,4),MID(A2,4,2),LEFT(A2,2))`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/fechas-como-texto-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Números texto` · Por qué SUMA devuelve 0 cuando los números están guardados como texto

Si una columna de importes se importó como texto (con triángulo verde o espacios no separables NBSP), SUMA() los ignora silenciosamente y reporta totales menores a los reales.

- **Fórmula con error:** `=SUMA(B2:B50)`
- **Solución (ES):** `=SUMA(INDICE(--SUSTITUIR(ESPACIOS(B2:B50);CARACTER(160);"");0))`
- **Solución (EN):** `=SUM(INDEX(--SUBSTITUTE(TRIM(B2:B50),CHAR(160),""),0))`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/numeros-como-texto-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `BUSCARV falso` · Por qué BUSCARV devuelve un dato equivocado o el valor anterior

Cuando omites el cuarto argumento de BUSCARV (FALSO o 0), Excel usa coincidencia aproximada por defecto y devuelve resultados erróneos silenciosos si la tabla no está ordenada.

- **Fórmula con error:** `=BUSCARV(A2;Catalogo!A:C;3)`
- **Solución (ES):** `=BUSCARV(A2;Catalogo!$A$2:$C$500;3;FALSO)`
- **Solución (EN):** `=VLOOKUP(A2,Catalogo!$A$2:$C$500,3,FALSE)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/buscarv-no-encuentra-coincidencia/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `SUMAR.SI.CONJUNTO` · Cómo corregir #¡VALOR! en SUMAR.SI.CONJUNTO por rangos desiguales

SUMAR.SI.CONJUNTO exige que el rango de suma y todos los rangos de criterio tengan exactamente la misma cantidad de filas; una fila de diferencia dispara #¡VALOR!.

- **Fórmula con error:** `=SUMAR.SI.CONJUNTO(D2:D100;B2:B99;"Pagado")`
- **Solución (ES):** `=SUMAR.SI.CONJUNTO(Tabla[Importe];Tabla[Estado];"Pagado")`
- **Solución (EN):** `=SUMIFS(Tabla[Importe],Tabla[Estado],"Pagado")`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/sumar-si-conjunto-rangos-desiguales/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Dinámica desactualizada` · Por qué tu tabla dinámica no incluye las filas nuevas del mes

Las tablas dinámicas basadas en rangos fijos (A1:F200) dejan fuera las filas nuevas que agregas debajo (fila 201 en adelante) aunque presiones Actualizar.

- **Fórmula con error:** `Origen fijo: Ventas!$A$1:$F$200`
- **Solución (ES):** `Origen en Tabla: TablaVentas`
- **Solución (EN):** `Source Table: TablaVentas`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/tabla-dinamica-no-actualiza/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Duplicados` · Cómo detectar y evitar duplicados al cruzar ventas y clientes

Cuando la tabla catálogo contiene un mismo ID repetido, los cruces multiplican filas o toman solo la primera coincidencia y ocultan errores de precios o cobranzas.

- **Fórmula con error:** `=BUSCARX(A2;Catalogo!A:A;Catalogo!B:B)`
- **Solución (ES):** `=CONTAR.SI(Catalogo!$A$2:$A$500;A2)>1`
- **Solución (EN):** `=COUNTIF(Catalogo!$A$2:$A$500,A2)>1`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/duplicados-en-cruce-datos/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `PQ Tipo` · Cómo evitar errores de conversión de tipo en Power Query

Al importar CSV o Excel con configuraciones regionales distintas (punto vs coma decimal o fecha MDY vs DMY), el paso automático «Tipo cambiado» de Power Query genera filas con Error.

- **Fórmula con error:** `Table.TransformColumnTypes(Origen, {{"Importe", type number}})`
- **Solución (ES):** `Usar tipo con configuración regional (en-US o es-ES)`
- **Solución (EN):** `Table.TransformColumnTypes(Source, {{"Amount", type number}}, "en-US")`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/power-query-error-tipo-columna/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `PQ Ruta` · Cómo evitar que Power Query falle al mover carpetas o cambiar de PC

Las consultas generadas con rutas absolutas (`C:\Users\...`) se rompen apenas envías el libro a un colega o cambias el nombre de la carpeta mensual.

- **Fórmula con error:** `Excel.Workbook(File.Contents("C:\Users\Juan\ventas.xlsx"))`
- **Solución (ES):** `Parámetro CarpetaOrigen + Folder.Files(CarpetaOrigen)`
- **Solución (EN):** `Folder.Files(CarpetaOrigen)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/power-query-ruta-archivo-rota/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Texto literal` · Por qué Excel muestra la fórmula escrita en vez del resultado

Si ves `=SUMA(B2:B10)` impreso literalmente en la celda, la celda tenía formato Texto antes de escribir la fórmula o está activado el modo Mostrar fórmulas.

- **Fórmula con error:** `Celda con formato @ (Texto)`
- **Solución (ES):** `Cambiar formato a General + F2 + Enter`
- **Solución (EN):** `Format as General + F2 + Enter`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/formula-muestra-texto-no-calcula/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Porcentaje ×100` · Por qué Excel muestra 2500 % cuando escribes 25 y aplicas formato %

Excel almacena los porcentajes como fracciones decimales (0,25 = 25 %). Aplicar formato % a un número entero como 25 lo multiplica visualmente por 100.

- **Fórmula con error:** `Celda=25 con formato % -> 2500%`
- **Solución (ES):** `Escribir 0,25 (o 25%) antes de multiplicar`
- **Solución (EN):** `Enter 0.25 (or 25%) before multiplying`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/porcentajes-multiplicados-100/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Falta $` · Por qué la fórmula funciona en la fila 2 y falla al arrastrarla

Al copiar una fórmula hacia abajo, Excel desplaza las referencias relativas (B1 pasa a B2, B3...); si una celda guarda un tipo de cambio, IVA o comisión única, debes fijarla con $.

- **Fórmula con error:** `=B2*E1`
- **Solución (ES):** `=B2*$E$1`
- **Solución (EN):** `=B2*$E$1`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/referencia-absoluta-olvidada/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Coma vs ;` · Error de sintaxis en Excel: cuándo usar punto y coma (;) o coma (,)

Según la configuración regional del sistema operativo (España y gran parte de Latinoamérica usan ; mientras México y EE. UU. suelen usar ,), pegar una fórmula con el separador opuesto dispara un error de sintaxis.

- **Fórmula con error:** `=SI(A2>10, "Alto", "Bajo")`
- **Solución (ES):** `=SI(A2>10;"Alto";"Bajo")`
- **Solución (EN):** `=IF(A2>10,"High","Low")`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/separador-coma-punto-y-coma/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `SI anidado` · Cómo reemplazar 5 SI() anidados ilegibles por SI.CONJUNTO o BUSCARX

Anidar demasiados SI() produce paréntesis perdidos, rangos superpuestos y reglas imposibles de auditar cuando cambian las escalas de comisiones o descuentos.

- **Fórmula con error:** `=SI(A2<100;5%;SI(A2<500;10%;SI(A2<1000;15%;20%)))`
- **Solución (ES):** `=BUSCARX(A2;$E$2:$E$5;$F$2:$F$5;0;-1)`
- **Solución (EN):** `=XLOOKUP(A2,$E$2:$E$5,$F$2:$F$5,0,-1)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/si-anidado-complejo/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `CONTAR.SI fechas` · Cómo contar registros entre dos fechas sin que CONTAR.SI.CONJUNTO dé 0

Al filtrar fechas en CONTAR.SI.CONJUNTO o SUMAR.SI.CONJUNTO, escribir ">=F1" compara contra el texto literal «F1» en vez del valor de la celda.

- **Fórmula con error:** `=CONTAR.SI.CONJUNTO(A2:A50;">=F1";A2:A50;"<=G1")`
- **Solución (ES):** `=CONTAR.SI.CONJUNTO(A2:A50;">="&F1;A2:A50;"<="&G1)`
- **Solución (EN):** `=COUNTIFS(A2:A50,">="&F1,A2:A50,"<="&G1)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/contar-si-mayores-fechas/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `BUSCARX 2 claves` · Cómo buscar con dos criterios a la vez en Excel (cliente + mes)

BUSCARV solo admite una columna clave; para cruzar por dos condiciones simultáneas (como Producto + País o Cliente + Mes), concatena claves o multiplica condiciones booleanas en BUSCARX.

- **Fórmula con error:** `=BUSCARV(A2&B2;Datos!A:D;4;0)`
- **Solución (ES):** `=BUSCARX(1;(Datos!$A$2:$A$500=A2)*(Datos!$B$2:$B$500=B2);Datos!$D$2:$D$500;"Sin dato")`
- **Solución (EN):** `=XLOOKUP(1,(Datos!$A$2:$A$500=A2)*(Datos!$B$2:$B$500=B2),Datos!$D$2:$D$500,"No data")`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/buscarx-dos-criterios/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `SUMA filtrada` · Por qué SUMA no cambia cuando filtras una tabla y cómo usar SUBTOTALES

La función SUMA() siempre suma todas las filas del rango, incluidas las filas ocultas por un autofiltro, lo que lleva a leer totales falsos al filtrar por país o vendedor.

- **Fórmula con error:** `=SUMA(D2:D500)`
- **Solución (ES):** `=SUBTOTALES(9;D2:D500)`
- **Solución (EN):** `=SUBTOTAL(9,D2:D500)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/suma-con-filtros-subtotales/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Espacios ocultos` · Cómo limpiar caracteres invisibles y saltos de línea al importar datos

Al exportar desde CRM, ERP o páginas web aparecen espacios no separables (CHAR 160) y saltos de línea ocultos que hacen fallar cruces y duplican etiquetas en tablas dinámicas.

- **Fórmula con error:** `=ESPACIOS(A2)`
- **Solución (ES):** `=ESPACIOS(LIMPIAR(SUSTITUIR(A2;CARACTER(160);" ")))`
- **Solución (EN):** `=TRIM(CLEAN(SUBSTITUTE(A2,CHAR(160)," ")))`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/espacios-invisibles-csv/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## `Promedio ponderado` · Por qué PROMEDIO() miente en márgenes y precios y cómo usar SUMAPRODUCTO

Sacar un promedio simple de porcentajes o precios unitarios trata igual un producto con 1 venta que otro con 500 ventas, distorsionando completamente el margen real del negocio.

- **Fórmula con error:** `=PROMEDIO(C2:C20)`
- **Solución (ES):** `=SUMAPRODUCTO(B2:B20;C2:C20)/SUMA(B2:B20)`
- **Solución (EN):** `=SUMPRODUCT(B2:B20,C2:C20)/SUM(B2:B20)`
- **Guía paso a paso:** https://normateo.com/recursos/excel/errores/promedio-ponderado-excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es
