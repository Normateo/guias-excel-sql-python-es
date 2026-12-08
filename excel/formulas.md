# 32 Fórmulas de Excel y Google Sheets en Español e Inglés

> Practica estas fórmulas en vivo directamente en tu navegador (gratis, sin registro): https://normateo.com/recursos/excel/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## BUSCARX básico para traer precios desde una lista de productos

Reemplaza BUSCARV sin depender de que la clave esté en la primera columna y sin mostrar errores #N/D.

- **Español:** `=BUSCARX(A2; Lista!$A$2:$A$500; Lista!$C$2:$C$500; "SKU sin alta")`
- **Inglés:** `=XLOOKUP(A2, Lista!$A$2:$A$500, Lista!$C$2:$C$500, "SKU sin alta")`
- **Error frecuente:** Si no pasas el 4.º argumento (si_no_se_encuentra), un solo código faltante rompe la suma total con #N/D.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/buscarx-basico/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## BUSCARX con dos criterios (Producto + Sucursal o Mes)

Trae un precio o meta cuando una sola columna se repite y necesitas combinar dos claves.

- **Español:** `=BUSCARX(A2&"|"&B2; Datos!$A$2:$A$500&"|"&Datos!$B$2:$B$500; Datos!$C$2:$C$500; 0)`
- **Inglés:** `=XLOOKUP(A2&"|"&B2, Datos!$A$2:$A$500&"|"&Datos!$B$2:$B$500, Datos!$C$2:$C$500, 0)`
- **Error frecuente:** Agrega siempre un separador como "|" al concatenar; si no, «AB»+«C» choca con «A»+«BC».
- **Caso completo:** https://normateo.com/recursos/excel/formulas/buscarx-dos-criterios/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## BUSCARX sin errores #N/D y control de códigos sin alta

Audita automáticamente una exportación mensual antes de sumar facturación.

- **Español:** `=SI(BUSCARX(B2; Catalogo!$A$2:$A$200; Catalogo!$B$2:$B$200; "REVISAR")="REVISAR"; "Falta alta"; "OK")`
- **Inglés:** `=IF(XLOOKUP(B2, Catalogo!$A$2:$A$200, Catalogo!$B$2:$B$200, "REVISAR")="REVISAR", "Falta alta", "OK")`
- **Error frecuente:** No ocultes un código faltante convirtiéndolo silenciosamente en 0 sin una columna de control visible.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/buscarx-si-no-encuentra/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## SUMAR.SI.CONJUNTO por rango de fechas (ventas de un mes exacto)

Suma únicamente ventas pagadas dentro del mes calendario sin crear columnas auxiliares manuales.

- **Español:** `=SUMAR.SI.CONJUNTO(Ventas!$D$2:$D$900; Ventas!$A$2:$A$900; ">="&FECHA(2026;11;1); Ventas!$A$2:$A$900; "<"&FECHA(2026;12;1); Ventas!$E$2:$E$900; "pagado")`
- **Inglés:** `=SUMIFS(Ventas!$D$2:$D$900, Ventas!$A$2:$A$900, ">="&DATE(2026,11,1), Ventas!$A$2:$A$900, "<"&DATE(2026,12,1), Ventas!$E$2:$E$900, "pagado")`
- **Error frecuente:** Fija el límite final en el primer día del mes siguiente con <. Así entran las ventas con hora del 30 de noviembre, incluida una de las 17:45.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/sumar-si-conjunto-fecha/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## SUMAR.SI.CONJUNTO por sucursal y canal de venta

Construye una matriz comercial limpia (filas = sucursales, columnas = canales) arrastrando una sola fórmula.

- **Español:** `=SUMAR.SI.CONJUNTO($E$2:$E$500; $B$2:$B$500; $H2; $C$2:$C$500; I$1; $F$2:$F$500; "pagado")`
- **Inglés:** `=SUMIFS($E$2:$E$500, $B$2:$B$500, $H2, $C$2:$C$500, I$1, $F$2:$F$500, "pagado")`
- **Error frecuente:** Todos los rangos deben tener exactamente la misma cantidad de filas; si uno llega a 500 y otro a 499 devuelve #¡VALOR!.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/sumar-si-conjunto-sucursal/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Detectar pedidos o facturas duplicadas con CONTAR.SI

Evita facturar o sumar dos veces el mismo comprobante al consolidar exportaciones.

- **Español:** `=SI(CONTAR.SI($A$2:$A$500; A2)>1; "DUPLICADO"; "Único")`
- **Inglés:** `=IF(COUNTIF($A$2:$A$500, A2)>1, "DUPLICADO", "Único")`
- **Error frecuente:** Asegúrate de quitar espacios ocultos con ESPACIOS() antes de comparar claves importadas de CSV.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/contar-si-conjunto-duplicados/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## SI.ERROR para dividir porcentajes sin romper el tablero con #¡DIV/0!

Mantiene limpios los indicadores de margen y conversión en meses sin ventas o con denominador cero.

- **Español:** `=SI.ERROR(B2/A2; 0)`
- **Inglés:** `=IFERROR(B2/A2, 0)`
- **Error frecuente:** No envuelvas toda una planilla compleja en SI.ERROR(;0) sin auditar antes: puede esconder errores reales de referencia.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/si-error-limpio/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## INDICE + COINCIDIR para Excel antiguo (alternativa universal a BUSCARX)

Escribe el código a buscar en A2. COINCIDIR encuentra su posición en la columna A de la hoja Catalogo e INDICE devuelve el costo de la columna C en esa posición.

- **Español:** `=INDICE(Catalogo!$C$2:$C$500; COINCIDIR(A2; Catalogo!$A$2:$A$500; 0))`
- **Inglés:** `=INDEX(Catalogo!$C$2:$C$500, MATCH(A2, Catalogo!$A$2:$A$500, 0))`
- **Error frecuente:** Siempre pasa 0 como último argumento de COINCIDIR para exigir coincidencia exacta.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/indice-coincidir/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## FILTRAR dinámico para extraer solo clientes con saldo vencido

Genera una lista viva que se actualiza sola al cambiar el estado de cobro sin tocar filtros manuales.

- **Español:** `=FILTRAR(A2:D500; (C2:C500="Pendiente")*(D2:D500<HOY()); "Sin vencidos")`
- **Inglés:** `=FILTER(A2:D500, (C2:C500="Pendiente")*(D2:D500<TODAY()), "Sin vencidos")`
- **Error frecuente:** Para combinar condiciones tipo «Y» dentro de FILTRAR multiplica paréntesis con * en vez de usar Y().
- **Caso completo:** https://normateo.com/recursos/excel/formulas/filtrar-dinamico/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## UNICOS para obtener la lista limpia de clientes o SKU distintos

Crea catálogos maestros y encabezados de tablero sin copiar y pegar manualmente.

- **Español:** `=ORDENAR(UNICOS(FILTRAR(B2:B500; B2:B500<>"")))`
- **Inglés:** `=SORT(UNIQUE(FILTER(B2:B500, B2:B500<>"")))`
- **Error frecuente:** Usa FILTRAR(...<>"") adentro para evitar que aparezca un 0 al final por celdas vacías.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/unicos-lista-clientes/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Conciliar facturas emitidas contra transferencias acreditadas

Muestra el saldo exacto pendiente de cobro por factura incluso si el cliente pagó en dos transferencias parciales.

- **Español:** `=B2-SUMAR.SI(Banco!$A$2:$A$500; A2; Banco!$C$2:$C$500)`
- **Inglés:** `=B2-SUMIF(Banco!$A$2:$A$500, A2, Banco!$C$2:$C$500)`
- **Error frecuente:** Verifica que los importes bancarios estén cargados como número y no como texto con símbolo $.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/conciliar-cobranzas-ars/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Despejar precio mínimo desde margen neto objetivo sobre venta

Define las celdas con los nombres de la fórmula del idioma elegido. Resta comisión, impuestos y margen objetivo al 100 % y redondea el precio al siguiente múltiplo de $100. La suma de los tres porcentajes debe ser menor al 100 %.

- **Español:** `=REDONDEAR.MAS((Costo+Envio+CargoFijo)/(1-ComisionPct-ImpuestosPct-MargenObjPct); -2)`
- **Inglés:** `=ROUNDUP((Cost+Shipping+FixedFee)/(1-FeePct-TaxPct-TargetMarginPct), -2)`
- **Error frecuente:** Nunca multipliques Costo * (1 + Comisión + Margen): la comisión se cobra sobre el precio final.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/margen-bruto-y-neto/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Comisión escalonada de vendedores por tramos de facturación (SI.CONJUNTO)

Liquida comisiones comerciales sin anidar cuatro SI() ilegibles.

- **Español:** `=B2*SI.CONJUNTO(B2>=5000000; 0,06; B2>=2500000; 0,045; VERDADERO; 0,03)`
- **Inglés:** `=B2*IFS(B2>=5000000, 0.06, B2>=2500000, 0.045, TRUE, 0.03)`
- **Error frecuente:** Ordena los tramos siempre de mayor a menor porque SI.CONJUNTO frena en la primera condición verdadera.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/comision-vendedores-tramos/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Alerta automática de reposición de stock y unidades a comprar

Compara stock actual contra punto mínimo y calcula cuántas unidades pedir para volver al stock objetivo.

- **Español:** `=SI(C2<=D2; "REPONER "&(E2-C2)&" u."; "OK")`
- **Inglés:** `=IF(C2<=D2, "REPONER "&(E2-C2)&" u.", "OK")`
- **Error frecuente:** Calcula el saldo actual desde la tabla de movimientos con SUMAR.SI en lugar de sobrescribir el número a mano.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/stock-minimo-alerta/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Aging de cobranzas: clasificar deuda en 0-30, 31-60 y +60 días

Prioriza la gestión semanal de cobranzas concentrándote en facturas vencidas más antiguas.

- **Español:** `=SI(E2="Pagado"; "Al día"; SI.CONJUNTO(HOY()-D2<=0; "Por vencer"; HOY()-D2<=30; "1-30 días"; HOY()-D2<=60; "31-60 días"; VERDADERO; "+60 días"))`
- **Inglés:** `=IF(E2="Pagado", "Al día", IFS(TODAY()-D2<=0, "Por vencer", TODAY()-D2<=30, "1-30 días", TODAY()-D2<=60, "31-60 días", TRUE, "+60 días"))`
- **Error frecuente:** Asegúrate de excluir primero las facturas ya pagadas para no mezclar fechas antiguas cobradas.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/antiguedad-saldos-vencidos/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Variación porcentual mes contra mes (ventas reales vs inflación)

Mide el crecimiento mensual en moneda local y permite contrastarlo con el IPC del mes para ver crecimiento real.

- **Español:** `=SI.ERROR((B3-B2)/B2; 0)`
- **Inglés:** `=IFERROR((B3-B2)/B2, 0)`
- **Error frecuente:** Siempre divide por el período ANTERIOR (B2), nunca por el período actual (B3).
- **Caso completo:** https://normateo.com/recursos/excel/formulas/variacion-mensual-inflacion/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Ticket promedio por canal excluyendo pedidos cancelados

Compara cuánto gasta cada comprador en Mercado Libre frente a tu tienda propia.

- **Español:** `=SI.ERROR(SUMAR.SI.CONJUNTO($D$2:$D$500;$B$2:$B$500;G2;$E$2:$E$500;"pagado")/CONTAR.SI.CONJUNTO($B$2:$B$500;G2;$E$2:$E$500;"pagado"); 0)`
- **Inglés:** `=IFERROR(SUMIFS($D$2:$D$500,$B$2:$B$500,G2,$E$2:$E$500,"pagado")/COUNTIFS($B$2:$B$500,G2,$E$2:$E$500,"pagado"), 0)`
- **Error frecuente:** Usar PROMEDIO.SI sin filtrar cancelados distorsiona el ticket real si tienes devoluciones en $0.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/ticket-promedio-por-canal/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Limpiar guiones y validar largo de 11 dígitos en un CUIT hispanohablante

Normaliza CUITs cargados con o sin guiones antes de cruzar facturas contra facturación electrónica.

- **Español:** `=LET(cuit;SUSTITUIR(ESPACIOS(A2);"-";"");SI(SI.ERROR(Y(LARGO(cuit)=11;TEXTO(VALOR(cuit);"00000000000")=cuit);FALSO);cuit;"CUIT inválido"))`
- **Inglés:** `=LET(cuit,SUBSTITUTE(TRIM(A2),"-",""),IF(IFERROR(AND(LEN(cuit)=11,TEXT(VALUE(cuit),"00000000000")=cuit),FALSE),cuit,"CUIT inválido"))`
- **Error frecuente:** El control revisa el formato de once dígitos. Para validar el dígito verificador o el estado de inscripción necesitas un control adicional.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/extraer-cuit-texto/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Extraer el primer nombre de una columna de contactos

Extrae el primer nombre limpio para personalizar correos sin fallar si falta el apellido.

- **Español:** `=IZQUIERDA(ESPACIOS(A2); HALLAR(" "; ESPACIOS(A2)&" ")-1)`
- **Inglés:** `=LEFT(TRIM(A2), SEARCH(" ", TRIM(A2)&" ")-1)`
- **Error frecuente:** Concatenar &" " dentro de HALLAR evita error #¡VALOR! cuando la celda tiene una sola palabra.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/separar-nombre-apellido/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Calcular fecha de entrega sumando solo días hábiles (DIA.LAB)

Estima plazos reales de despacho o acreditación descontando sábados, domingos y feriados hispanohablante.

- **Español:** `=DIA.LAB(A2; B2; Feriados!$A$2:$A$20)`
- **Inglés:** `=WORKDAY(A2, B2, Feriados!$A$2:$A$20)`
- **Error frecuente:** Escribe los feriados como fechas reales en la hoja Feriados. En el tercer caso la compra entra el lunes 7 de diciembre, se excluye el feriado del martes 8 y el segundo día hábil es el jueves 10.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/fechas-dias-habiles/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Agrupar fechas por mes en formato uniforme AAAA-MM con TEXTO

Permite ordenar meses cronológicamente (2026-09, 2026-10, 2026-11) en tablas dinámicas y SUMAR.SI.

- **Español:** `=TEXTO(A2; "aaaa-mm")`
- **Inglés:** `=TEXT(A2, "yyyy-mm")`
- **Error frecuente:** En inglés el formato es "yyyy-mm" y en español "aaaa-mm"; si cambias de idioma revisa el código.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/resumen-mensual-texto/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Top 5 productos por facturación con ORDENAR y TOMAR

Arma el ranking ejecutivo de los 5 SKU que generan más facturación sin ordenar la tabla fuente a mano.

- **Español:** `=TOMAR(ORDENAR(A2:C50; 3; -1); 5)`
- **Inglés:** `=TAKE(SORT(A2:C50, 3, -1), 5)`
- **Error frecuente:** Usa -1 en orden para descendente (de mayor a menor); 1 ordena de menor a mayor.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/top-5-productos-ordenar/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Comparar lista nueva del proveedor contra lista anterior (% aumento)

Detecta al instante qué artículos subieron más de 10 % para actualizar tus publicaciones hoy mismo.

- **Español:** `=SI.ERROR((B2-BUSCARX(A2; Anterior!$A$2:$A$500; Anterior!$B$2:$B$500))/BUSCARX(A2; Anterior!$A$2:$A$500; Anterior!$B$2:$B$500); "Nuevo SKU")`
- **Inglés:** `=IFERROR((B2-XLOOKUP(A2, Anterior!$A$2:$A$500, Anterior!$B$2:$B$500))/XLOOKUP(A2, Anterior!$A$2:$A$500, Anterior!$B$2:$B$500), "Nuevo SKU")`
- **Error frecuente:** Filtra primero códigos repetidos en la lista nueva del proveedor antes de correr el cruce.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/cruzar-dos-listas-precios/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Contar cuántos pedidos traen SKU sin alta antes de cerrar el mes

Actúa como semáforo de calidad: si el contador es > 0, el cierre mensual aún no puede publicarse.

- **Español:** `=CONTAR.SI(C2:C500; "SKU sin alta")`
- **Inglés:** `=COUNTIF(C2:C500, "SKU sin alta")`
- **Error frecuente:** Pon siempre la celda de controles en la fila 1 del tablero para que nadie envíe un reporte incompleto.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/validacion-sku-sin-alta/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Discriminar neto gravado e IVA 21 % desde un precio final con IVA incluido

Separa base imponible neta e IVA correctamente (dividiendo por 1,21, nunca restando 21 % directo).

- **Español:** `=REDONDEAR(A2/1,21; 2)`
- **Inglés:** `=ROUND(A2/1.21, 2)`
- **Error frecuente:** Multiplicar por 0,79 es un error clásico: $12.100 × 0,79 da $9.559 en vez de $10.000.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/calcular-iva-discriminado/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Saldo acumulado semanal de flujo de caja en moneda local

Carga $50.000 en D1 como saldo inicial. En D2 suma los cobros de B2, resta los pagos de C2 y copia la fórmula hacia abajo durante cuatro semanas.

- **Español:** `=D1+B2-C2`
- **Inglés:** `=D1+B2-C2`
- **Error frecuente:** Carga cada venta en la semana real de acreditación bancaria/MP, no en la fecha de factura.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/proyeccion-caja-4-semanas/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Punto de equilibrio en unidades a vender por mes (REDONDEAR.MAS)

Indica cuántas ventas mínimas necesitas cada mes para cubrir alquiler, sueldos y servicios.

- **Español:** `=REDONDEAR.MAS(CostosFijos/(PrecioUnitario-CostoVariableUnitario); 0)`
- **Inglés:** `=ROUNDUP(FixedCosts/(UnitPrice-UnitVariableCost), 0)`
- **Error frecuente:** Usa REDONDEAR.MAS a 0 decimales porque no puedes vender 0,4 de un producto.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/punto-de-equilibrio-unidades/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Tasa de conversión entre pasos del embudo comercial

Toma B2 como cantidad de visitas y B3 como inicios de checkout. Pega la fórmula en C3, aplica formato de porcentaje y copia hacia abajo para comparar cada etapa con la anterior.

- **Español:** `=SI.ERROR(B3/B2; "")`
- **Inglés:** `=IFERROR(B3/B2, "")`
- **Error frecuente:** Mide siempre sobre la misma ventana temporal y excluyendo tráfico de pruebas internas.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/tasa-conversion-embudo/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Precio mayorista automático según cantidad comprada

Cotiza packs y ventas mayoristas al instante manteniendo el piso de margen protegido.

- **Español:** `=B2*C2*(1-SI.CONJUNTO(B2>=50; 0,2; B2>=20; 0,12; B2>=10; 0,06; VERDADERO; 0))`
- **Inglés:** `=B2*C2*(1-IFS(B2>=50, 0.2, B2>=20, 0.12, B2>=10, 0.06, TRUE, 0))`
- **Error frecuente:** Comprueba que el mayor tramo de descuento siga dejando margen positivo sobre el costo de reposición.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/descuento-por-volumen/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## PROMEDIO.SI.CONJUNTO para tiempo medio de entrega por correo

Compara demora real en días hábiles por operador logístico solo sobre envíos efectivamente entregados.

- **Español:** `=SI.ERROR(PROMEDIO.SI.CONJUNTO($D$2:$D$500; $B$2:$B$500; F2; $C$2:$C$500; "Entregado"); 0)`
- **Inglés:** `=IFERROR(AVERAGEIFS($D$2:$D$500, $B$2:$B$500, F2, $C$2:$C$500, "Entregado"), 0)`
- **Error frecuente:** Si no hay coincidencias PROMEDIO.SI.CONJUNTO devuelve #¡DIV/0!; envolvelo siempre en SI.ERROR.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/promedio-si-conjunto/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Margen promedio ponderado de todo el catálogo con SUMAPRODUCTO

Calcula el margen real del negocio ponderado por el volumen en moneda local de cada producto, no un promedio simple engañoso.

- **Español:** `=SI.ERROR(SUMAPRODUCTO(B2:B50; C2:C50)/SUMA(B2:B50); 0)`
- **Inglés:** `=IFERROR(SUMPRODUCT(B2:B50, C2:C50)/SUM(B2:B50), 0)`
- **Error frecuente:** Un promedio simple entre un producto que vende $800.000 y uno que vende $50.000 te miente sobre tu ganancia real.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/sumaproducto-ponderado/?utm_source=github&utm_medium=oss&utm_campaign=guias-es

## Facturación neta restando notas de crédito sin duplicar signos

Pon el tipo en B y el importe numérico en C. Suma las facturas y descontá el valor absoluto de cada nota de crédito.

- **Español:** `=SUMAR.SI($B$2:$B$500;"Factura";$C$2:$C$500)-SUMAPRODUCTO(--($B$2:$B$500="Nota de crédito");ABS($C$2:$C$500))`
- **Inglés:** `=SUMIF($B$2:$B$500,"Factura",$C$2:$C$500)-SUMPRODUCT(--($B$2:$B$500="Nota de crédito"),ABS($C$2:$C$500))`
- **Error frecuente:** En exportaciones de sistemas ERP revisa siempre si las notas de crédito vienen con signo menos o en positivo antes de sumar.
- **Caso completo:** https://normateo.com/recursos/excel/formulas/notas-de-credito-neto/?utm_source=github&utm_medium=oss&utm_campaign=guias-es
