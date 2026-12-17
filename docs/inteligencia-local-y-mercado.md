# Inteligencia territorial y de mercado

## Territorio operativo

- Centro: San Patricio del Chañar, Neuquén.
- Radio de trabajo: **30 km geográficos** desde el centro.
- Localidades que deben estar contempladas: San Patricio del Chañar, Campo Grande, Barda del Medio y Contralmirante Cordero.
- También se investigan chacras, establecimientos rurales, parajes y sectores productivos comprendidos en el radio.
- Añelo, Centenario, Vista Alegre y Neuquén capital quedan fuera del radar local por defecto. Solo se incorporan como contexto regional si una oportunidad concreta justifica ampliar el alcance y se etiqueta como externa.

La distancia debe calcularse con coordenadas verificadas, no con kilómetros por ruta. Las localidades nombradas se incluyen como áreas de búsqueda, pero su clasificación final dentro del radio requiere validación cartográfica. Una señal sin ubicación comprobable no se presenta como oportunidad local confirmada.

## Vigencia y fecha de corte

La fecha de referencia es la fecha real de cada ejecución. La configuración inicial se fija el **17 de diciembre de 2026**.

Reglas obligatorias:
1. Una convocatoria solo es **vigente** si la fuente oficial u organizadora confirma que está abierta en la fecha de consulta y su fecha límite aún no pasó, o declara expresamente que permanece abierta.
2. Si la fecha límite ya pasó, se marca **vencida** y se excluye del tablero de oportunidades activas.
3. Si no hay bases, estado actual o fecha límite verificable, queda **pendiente de verificación**. Nunca se promociona como abierta.
4. Un evento solo puede aparecer como próximo si su fecha es posterior a la fecha de ejecución y una fuente organizadora confirma fecha, lugar y horario.
5. Las noticias y resultados RSS son pistas para investigar, no prueba de vigencia, contratación, presupuesto o demanda.
6. Cada registro debe conservar URL de fuente, fecha de publicación/actualización, fecha de consulta, localidad, fecha límite o fecha del evento, estado y nivel de confianza.

## Objetivo

Observar movimiento económico y social real dentro del territorio, sin confundir información general con oportunidades para Ocarina.

## Capas de inteligencia

1. **Convocatorias y programas:** solo convocatorias abiertas, con bases, elegibilidad, fecha límite y organismo responsable comprobados.
2. **Agenda futura:** eventos con fecha futura confirmada por organizador; separar eventos de oportunidades comerciales.
3. **Mercado y compradores:** comercios, bodegas, productores, instituciones, prestadores turísticos y organizaciones con necesidad audiovisual demostrable.
4. **Producción y territorio:** chacras, agroindustria, gastronomía, oficios, historia, patrimonio, naturaleza, educación, ciencia y tecnología.
5. **Precios y oferta:** Mercado Libre API como referencia nacional de precios publicados, nunca como prueba de precio local o de ventas.
6. **Redes públicas:** registrar enlaces públicos aportados y revisarlos; no automatizar acceso a grupos privados ni recopilar datos personales.

## Fuentes y límites

El recolector usa Google News RSS y consultas de páginas indexadas. No representa un rastreo exhaustivo de sitios municipales ni de redes sociales. Mercado Libre requiere autorización y puede responder con errores HTTP; si no hay datos válidos, el tablero debe decirlo sin completar valores estimados.

Fuentes locales prioritarias: Municipalidad de San Patricio del Chañar; organismos públicos de Campo Grande y Barda del Medio/Contralmirante Cordero; Neuquén Informa y Río Negro oficial cuando publiquen medidas que alcancen al territorio; organismos culturales, turísticos y productivos provinciales cuando sus bases sigan abiertas y la elegibilidad sea compatible.

## Escala de evidencia

- **Indicio:** mención detectada; no verificada.
- **Pendiente de verificación:** falta confirmar ubicación, fecha, bases, vigencia o fuente organizadora.
- **Vigente verificada:** convocatoria abierta comprobada a la fecha de ejecución.
- **Evento futuro confirmado:** fecha, horario, localidad y organizador comprobados.
- **Necesidad comercial verificada:** necesidad concreta y pública, con comprador/organización identificable; no implica presupuesto.
- **Prospecto calificado:** necesidad, decisor o canal institucional y siguiente paso comprobados.
- **Cliente:** relación comercial confirmada.

## Evaluación para Ocarina

Puntuar encaje con servicios, evidencia de necesidad, comprador identificable, margen potencial, recurrencia, costo/tiempo y riesgo. Máximo cinco prioridades activas. No convertir una noticia, un evento o una convocatoria vencida en una venta.

## Automatización

El recolector genera señales exploratorias. Los datos se proponen mediante Pull Request para revisión humana. Antes de fusionar, revisar vigencia, territorio y fuente original. La automatización no puede inventar presupuestos, contactos, compradores ni estado de convocatoria.

## Regla de publicación

Si no hay oportunidades vigentes verificadas, mostrar **“No se encontraron oportunidades vigentes verificadas en esta ejecución”**, no rellenar con programas vencidos ni resultados de otras ciudades.
