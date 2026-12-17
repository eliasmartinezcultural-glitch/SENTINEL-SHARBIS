# Inteligencia local y de mercado

## Objetivo
Observar movimiento económico y social real, no limitar la investigación a estadísticas y convocatorias. Base: San Patricio del Chañar. Expansión: Añelo, Centenario, Vista Alegre y Neuquén.

## Capas
1. **Precios y oferta:** Mercado Libre API para precios publicados de equipamiento audiovisual, tecnología y búsquedas de servicios. Guardar muestras, cantidad, mínimo, mediana, máximo, ciudad declarada y enlaces.
2. **Actividad pública:** RSS de noticias y páginas indexadas con búsquedas territoriales. Es un radar complementario, no un censo de redes.
3. **Redes y Marketplace:** registrar enlaces públicos de Facebook, Instagram y Marketplace mediante el formulario Señal local. Priorizar páginas de negocios, instituciones, clubes, eventos y emprendimientos.
4. **Necesidades:** detectar solicitudes repetidas, búsquedas de servicios, lanzamientos, eventos, promociones, aperturas, obras y actividades que puedan necesitar producción audiovisual.

## Fuentes y límites
Mercado Libre documenta recursos de búsqueda de publicaciones y precios. Puede requerir autorización, imponer límites o modificar campos. El precio publicado no demuestra una venta.
Documentación: https://developers.mercadolibre.com.ar/api-docs/items-y-busquedas y https://developers.mercadolibre.com.ar/api-de-precios

Meta Content Library cubre determinados contenidos públicos, incluidos listados públicos de Marketplace, pero tiene requisitos de acceso y restricciones de descarga. No se usará como recolector comercial abierto.
Documentación: https://developers.facebook.com/documentation/meta-content-library/content-library-api/overview y https://developers.facebook.com/documentation/meta-content-library/content-library

No iniciar sesión en cuentas ajenas, eludir controles, raspar grupos privados ni recopilar teléfonos privados, domicilios particulares, perfiles personales o datos sensibles.

## Escala de evidencia
- Indicio: una publicación o precio observado.
- Repetido: patrón visto en varias fuentes o fechas.
- Verificado: publicación, fecha, contexto y fuente confirmados.
- Oportunidad: necesidad concreta, comprador identificable y solución posible.
- Prospecto: organización real y canal comercial/institucional público comprobado.
- Cliente: relación comercial confirmada.

Una publicación aislada no es un cliente ni demuestra presupuesto. No confundir cantidad de avisos con ventas.

## Evaluación para Ocarina
Puntuar de 0 a 5: encaje con servicios, evidencia de necesidad, comprador identificable, potencial de margen, recurrencia, costo/tiempo de ejecución y riesgo. Máximo cinco prioridades activas.

## Automatización
El recolector consulta búsquedas de Mercado Libre y Google News RSS, guarda muestras y genera data/mercado-observado.json. El workflow diario genera artefacto y propone actualización mediante Pull Request para revisión humana. Las publicaciones de redes se agregan mediante el formulario y se validan antes de clasificarse.

## Resultado esperado
Detectar: productos con precios en movimiento, oportunidades para comprar equipo a buen valor, comercios que necesitan contenido, eventos sin registro profesional, servicios con demanda visible, emprendimientos nuevos y necesidades sociales que merezcan documentación audiovisual.
