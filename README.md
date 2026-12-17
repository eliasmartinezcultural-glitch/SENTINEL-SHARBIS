# OCARINA | Sistema Estratégico

Centro de dirección, inteligencia territorial, desarrollo comercial y gestión de proyectos de **Ocarina Producciones**.

## Mandato rector

Ocarina Producciones es el único centro estratégico del sistema. El objetivo es fortalecer su independencia profesional y económica mediante clientes, ingresos recurrentes, alianzas, financiamiento pertinente y proyectos sostenibles.

La relación laboral del fundador con la radio está expresamente excluida del organigrama, las prioridades y los indicadores. El fundador es propietario y autoridad final de Ocarina.

## Panel de control

El panel está construido en HTML, CSS y JavaScript estático y se publica con GitHub Pages:

- Panel ejecutivo: `index.html`.
- Equipo funcional: ocho roles coordinados.
- Radar de oportunidades: `data/oportunidades.json`.
- Cartera comercial: `data/prospectos.json`.
- Portafolio: `data/proyectos.json`.
- Agenda y decisiones: `data/agenda.json`, `data/decisiones.json`.
- Fuentes públicas: `data/fuentes.json`.
- Indicadores: `data/indicadores.json`.

## Ingreso estructurado de información

En la pestaña Issues del repositorio se pueden usar formularios para:
- Registrar oportunidades.
- Incorporar prospectos comerciales.
- Preparar decisiones que requieren aprobación del fundador.

Los formularios deben contener información pública y verificable. No incluir datos sensibles ni credenciales.

## Automatizaciones

- `.github/workflows/validar-sistema.yml`: valida JSON, estructura y sintaxis Python en cada cambio.
- `.github/workflows/publicar-pages.yml`: prepara y publica solo el panel, sus recursos y los datos destinados a visualización pública.
- `.github/workflows/monitor-fuentes.yml`: revisa diariamente la disponibilidad técnica de las fuentes registradas y genera un artefacto de auditoría.

El monitor comprueba disponibilidad HTTP, no valida el contenido, la vigencia de convocatorias ni la exactitud de estadísticas.

## Estructura del equipo

1. Secretaría Ejecutiva.
2. Dirección Estratégica.
3. Inteligencia Territorial y de Oportunidades.
4. Desarrollo Comercial y Alianzas.
5. Formulación y Gestión de Proyectos.
6. Administración y Sostenibilidad Económica.
7. Comunicación y Posicionamiento.
8. Auditoría y Control de Calidad.

Los roles son funciones del sistema, no personas contratadas ni agentes autónomos externos ya desplegados.

## Reglas de operación

- Evidencia antes que entusiasmo.
- Comprador o financiador identificable antes de invertir esfuerzo.
- Máximo cinco prioridades activas.
- No inventar contactos, cifras, precios, convocatorias ni resultados.
- El sistema investiga y prepara; el fundador autoriza gastos, contratos, envíos, publicaciones y compromisos externos.
- Proteger la caja y medir horas, costos, margen, riesgo y continuidad.
- Separar Ocarina, marca personal y empleo del fundador.

## Documentación

- `docs/mandato.md`
- `docs/organigrama.md`
- `docs/metodologia-oportunidades.md`
- `docs/operacion-y-seguridad.md`

## Estado real

La estructura, los registros iniciales, el panel, los formularios y los workflows están incorporados. La base de prospectos, oportunidades, proyectos e indicadores comienza vacía de forma deliberada: no se cargan datos ficticios. La conexión a fuentes de contenido y la investigación comercial profunda son etapas posteriores que requieren validación específica.
