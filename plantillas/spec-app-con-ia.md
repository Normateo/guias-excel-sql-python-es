# Plantilla de Especificación para Crear una App Web con IA (Normateo · 2026)

Completá esta hoja de una página **antes** de escribir el primer prompt en tu asistente de código.

## 1. Problema y usuario exacto
- **Quién usa esta herramienta:** (ej.: dueño de taller de reparación de celulares con 2 técnicos)
- **Qué tarea resuelve en menos de 2 minutos:** (ej.: cargar una orden, calcular presupuesto con repuesto y generar link de seguimiento)
- **Qué queda explícitamente FUERA de la v1:** (ej.: facturación AFIP, app móvil nativa, login social)

## 2. Flujo de pantallas (máximo 3 vistas en v1)
1. **Vista principal:**
2. **Acción crítica / formulario:**
3. **Confirmación / estado verificable:**

## 3. Contrato de datos (campos, tipos y límites)
| Campo | Tipo | Obligatorio | Regla de validación |
| --- | --- | --- | --- |
| `id` | string | Sí | Generado en el servidor |
| `cliente` | string | Sí | 2 a 80 caracteres, sin HTML crudo |
| `monto_ars` | integer | Sí | Entero >= 0 en pesos |
| `estado` | enum | Sí | `pendiente`, `aprobado`, `entregado` |

## 4. Casos de prueba obligatorios antes de publicar
- [ ] Entrada normal completa devuelve resultado exacto y persiste tras recargar.
- [ ] Entrada vacía, negativa o con `<script>` es rechazada con mensaje claro.
- [ ] En celular de 360 px de ancho no hay desborde horizontal ni botones ocultos.
- [ ] Ninguna clave de API, contraseña ni secreto aparece en el código cliente ni en Git.
