# TallerCheck, primera entrega

Caso ficticio de una persona que recibe equipos en un taller y necesita dar seguimiento a cada orden de trabajo.

| Campo | Regla de la práctica |
| --- | --- |
| codigo | Único. El servidor lo genera al aceptar el alta. |
| cliente | Texto de 2 a 80 caracteres después de quitar espacios externos. |
| equipo | Texto de 2 a 80 caracteres. Muestra el valor como texto. |
| presupuesto_um | Entero mayor o igual a cero en unidades monetarias de práctica. |
| estado | ingresado, en_reparacion, listo o entregado. |

## Tres vistas

1. **Alta**. Registra cliente, equipo y presupuesto. Devuelve el código y la etiqueta Abierta.
2. **Listado**. Filtra por estado y ordena del registro más reciente al más antiguo.
3. **Consulta por código**. Devuelve el estado al integrante autorizado del taller.

Pagos, aplicaciones móviles nativas e integraciones de mensajería quedan fuera de este ejercicio.

| Entrada | Resultado | Evidencia |
| --- | --- | --- |
| Datos válidos y presupuesto de 45.000 | Orden Abierta con un código nuevo | El registro se conserva al recargar |
| Presupuesto de −50 | Error de presupuesto | La cuenta de órdenes permanece igual |
| Código de otro taller | Respuesta equivalente a un código inexistente | La cuenta no recibe campos de la orden |

Registra los resultados con datos ficticios antes de pedirle otro cambio al asistente.
