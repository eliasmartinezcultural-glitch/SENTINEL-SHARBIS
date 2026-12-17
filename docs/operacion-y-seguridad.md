# Operación, seguridad y límites

## Qué está automatizado
- Validación de JSON y estructura en cada push.
- Publicación del panel mediante GitHub Pages cuando el workflow y Pages estén habilitados.
- Monitor diario de disponibilidad HTTP de las fuentes registradas; genera un artefacto de auditoría por 30 días.

## Qué no significa el monitor
- Un HTTP 200 no valida cifras, convocatorias ni requisitos.
- Una página inaccesible no demuestra que una institución haya cerrado.
- El monitor no extrae ni almacena automáticamente contenido editorial.
- La revisión humana sigue siendo obligatoria antes de calificar oportunidades.

## Frecuencia
El monitor corre diariamente a las 11:17 UTC y también puede ejecutarse manualmente desde Actions. El horario equivale a las 08:17 en Argentina (UTC-3).

## Seguridad
- No subir tokens, claves, contraseñas ni credenciales.
- Mantener permisos mínimos en Actions.
- No habilitar escrituras automáticas sobre registros comerciales hasta definir revisión y aprobación.
- No contactar organizaciones ni enviar propuestas sin autorización explícita del fundador.

## Procedimiento para incorporar una fuente
1. Verificar que sea una fuente primaria, oficial o institucional confiable.
2. Registrar URL exacta, organismo, territorio, frecuencia y tipo de información.
3. Confirmar que su uso automatizado no infrinja condiciones del sitio.
4. Incorporar una rutina de extracción solo si el contenido tiene estructura estable y fecha verificable.
5. Registrar fecha de consulta y conservar referencia al documento original.
