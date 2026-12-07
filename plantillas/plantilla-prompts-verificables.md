# Plantilla de prompt estructurado y lista de verificación (Normateo)

## Estructura base (Contexto · Tarea · Restricciones · Formato)
- **Rol y contexto:** Qué problema real estás resolviendo y para qué audiencia.
- **Datos de entrada:** Pegá el texto, tabla o notas reales (sin datos confidenciales ni contraseñas).
- **Tarea concreta:** Verbo observable (resumir, clasificar, detectar contradicciones, redactar borrador).
- **Restricciones:** «Usá solo la información provista. Si falta un dato, indicalo como [Falta dato] en lugar de inventarlo.»
- **Formato de salida:** Tabla, lista de 5 puntos o JSON con campos exactos.

## Control obligatorio antes de usar la respuesta
- [ ] ¿Verifiqué cada número, fecha y nombre propio contra la fuente original?
- [ ] ¿Quité información sensible o privada antes de enviar el prompt?
- [ ] ¿Confirmé que no haya citas, enlaces ni normas inventadas?
