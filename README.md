# OCARINA | Sistema Estratégico

Centro de dirección, inteligencia territorial, desarrollo comercial y gestión de proyectos de Ocarina Producciones.

## Identidad
Ocarina nació en agosto de 2024 en San Patricio del Chañar, Neuquén. Lema: **Historias, personas y territorio**. Ejes: cultura, turismo, historia, territorio, personas y naturaleza; órbita ampliada a vida social, educación, deportes, producción rural, agroindustria, gastronomía, comercio, ciencia, tecnología, oficios, ambiente, patrimonio y comunidad. No realiza cobertura política partidaria ni policiales. El empleo del fundador en radio está excluido de este sistema.

## Uso sencillo
La portada tiene accesos directos para clientes, oportunidades, decisiones y catálogo de servicios. El sistema organiza la complejidad detrás de esas tareas.

## Inteligencia local
El módulo **Pulso local** amplía las fuentes más allá de estadísticas e informes:
- Mercado Libre API: referencias de precios publicados y oferta de equipamiento/servicios.
- Google News RSS: noticias y páginas indexadas por búsquedas territoriales ampliadas a eventos, necesidades, servicios, comercio y temas documentales.
- Fuentes municipales de San Patricio del Chañar, Campo Grande, Contralmirante Cordero y Barda del Medio; Museo Histórico del Riego y organismos provinciales cuando una convocatoria vigente alcance al territorio. Añelo, Centenario y Neuquén capital quedan fuera del radar local de 30 km.
- Motor de decisión: recomendación explícita de inversión, señales de eventos, necesidades comerciales e historias posibles. Si faltan muestras comparables o demanda pagadora, recomienda no invertir todavía.
- Facebook, Instagram y Marketplace: incorporación de publicaciones públicas mediante enlaces aportados y revisión.
- Señales de comercios, eventos, emprendimientos, servicios, necesidades y cambios territoriales.

El recolector diario genera informes y propone cambios mediante Pull Request. Los precios publicados no son ventas; los avisos no son compradores; los indicios no son oportunidades verificadas. No se extraen grupos privados ni datos personales.

## Fuentes, filtros y conocimiento de Ocarina
El radar ejecuta una búsqueda diaria a las 07:35 de Argentina y combina:
- Fuentes oficiales municipales y provinciales.
- Medios locales y regionales: Chañar Digital, Diario Río Negro, Neuquén al Instante, NoticiasNQN, BARDO Noticias, Mejor Informado y LM Neuquén.
- Descubrimiento parcial de publicaciones públicas indexadas en Facebook, Instagram, TikTok, YouTube y LinkedIn.
- Fuentes sectoriales de cultura, turismo, audiovisual, compras públicas y economía.

La búsqueda social no equivale a una API ni a una lectura completa de redes. No accede a historias, grupos privados, cuentas cerradas ni publicaciones que requieren sesión. El contenido no indexado requiere URL pública aportada para revisión.

La curaduría aplica filtros de territorio por círculos de 0–5, 5–10, 10–20 y 20–30 km desde San Patricio del Chañar; fecha y vigencia; fuente primaria; duplicados; tipo de oportunidad; intención comercial; encaje con servicios de Ocarina; riesgo; inversión y esfuerzo. Solo las señales con ubicación desconocida quedan fuera de la lista local. El contexto regional externo se etiqueta aparte.

Investigación pública de la productora: `docs/investigacion-publica-ocarina.md` y `data/ocarina-public-profile.json`. La ficha distingue datos aportados por el titular de hallazgos públicos indexados. El inventario completo de Instagram, Facebook y YouTube sigue pendiente de auditoría directa; no se atribuyen automáticamente todas las publicaciones personales a Ocarina.

## Archivos
- Panel: index.html y assets/
- Registros: data/
- Documentación: docs/
- Formularios: .github/ISSUE_TEMPLATE/
- Automatizaciones: .github/workflows/
- Recolectores: tools/

Criterios de inversión y oportunidades: docs/criterios-decision-inversion-eventos-historias.md.

Documentación central: docs/mandato.md, docs/catalogo-servicios.md, docs/mapa-mercado-y-oportunidades.md, docs/manual-operativo-simple.md, docs/inteligencia-local-y-mercado.md, docs/oportunidad-bodega-malma.md, docs/registro-profesional-encine.md y docs/politica-inversion-calculadora.md, docs/paquetes-comerciales-ocarina.md y docs/idea-editorial-el-valle-en-pantalla.md.

## Automatizaciones y límites
Validación de JSON, Python y JavaScript, publicación con GitHub Pages, monitor técnico de fuentes y radar diario de mercado. Mercado Libre devolvió HTTP 403 en la prueba inicial. Un access token es temporal (aprox. 6 horas); guardar un token fijo como secreto no resuelve el barrido diario. La automatización estable requiere OAuth y renovación segura del refresh token rotativo. Nunca compartir tokens en el chat ni guardarlos en archivos. Los ocho roles son funciones documentadas, no agentes autónomos con IA conectada. Ninguna propuesta, contrato, gasto, pago o publicación se ejecuta sin autorización del fundador.


## Decisión de inversión y prospección
- La calculadora compra/alquiler del panel no guarda datos ni envía información; sirve para probar escenarios con trabajos confirmados.
- No se recomienda comprar sin margen neto, trabajos confirmados, cotizaciones comparables y reserva operativa.
- Prospectos se registran como hipótesis hasta verificar necesidad, presupuesto y decisor.
- Eventos anunciados no implican contratos audiovisuales. La cobertura gratuita no se usa como mecanismo de prospección por defecto.
