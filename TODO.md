# TODO — Foralum Solar

> Revisado: **11/11/2026**. Estado contrastado con los archivos locales y los acuerdos de esta conversación.
> Este documento es el backlog vigente. El texto anterior se conserva en [el archivo histórico](docs/TODO-historico-2026-09.md); sus propuestas no son tareas automáticamente aprobadas.
> Esta revisión actualiza documentación, no autoriza nuevas funcionalidades, publicación ni push.

## Leyenda y reglas

- `[x]` Implementado y comprobado en local; **no significa publicado**.
- `[ ]` Pendiente de implementación, revisión o prueba.
- `[?]` Necesita información, acceso o decisión de la empresa.
- `Diferido` Fuera del alcance actual.

No inventar marcas, garantías, cifras de ahorro, autonomías, sedes ni proyectos. Una confirmación comercial del responsable no equivale a una certificación técnica independiente. Para trabajo nuevo: recopilar lo imprescindible, presentar plan y esperar permiso explícito antes de modificar la web.

## 1. Decisiones confirmadas

Confirmadas por el usuario en esta conversación el 11/11/2026, salvo las direcciones procedentes del repositorio que se han conservado:

| Tema | Decisión vigente | Límites / datos pendientes |
|---|---|---|
| Cobertura | Instalaciones en **todo Euskadi** | No anunciar Cuenca como zona de instalación. |
| Sede | Conservar dirección de empresa en Motilla del Palancar | No confundir domicilio con cobertura comercial. |
| Delegación | Se conserva Bista-Eder Kalea 10, Eibar | Dirección preexistente; horarios y condiciones de atención no confirmados. |
| Identidad | Conservar el logo ilustrado actual y el tema azul claro de los fliers, sin rediseño | Decisión confirmada tras comparar A/B; ninguna propuesta ni sus fuentes se adopta. Estilos en el manual corporativo 1.1. |
| Ayudas | «Ya están disponibles las ayudas Eguzki Hotz» | No denominarla convocatoria 2027. Comprobar vigencia antes de publicar. |
| Calendario | Instalaciones previstas para **2027** | No equivale a una fecha de inicio garantizada. |
| Propuesta estándar | **10 kWp de paneles + 48 kWh de baterías** | Sujeta al estudio; no asumir capacidad útil ni subvencionabilidad total. |
| Calidad | Primeras marcas, cableado sobredimensionado, gestión de carga y descarga para favorecer la vida útil | Sin marcas/modelos, garantías o años de duración publicados como nuevos compromisos. |
| Solicitud propia | Tramitación gratuita, también si el cliente renuncia tras la aprobación | No implica concesión garantizada ni instalación gratuita. |
| Instalación | Anticipo → acopio → fecha acordada → aproximadamente una semana de trabajos, habitualmente lunes a viernes | No contar una semana desde el anticipo. |
| Cierre | Pruebas, legalización y gestión de compensación de excedentes | Plazos administrativos independientes. |
| Backup | Siempre se instala un **conmutador** para funcionamiento de respaldo | **Conmutación manual**, confirmada por el usuario. Tiempo de transferencia, cargas respaldadas y autonomía pendientes. |
| VE | Incluir cargadores de vehículo eléctrico | Modelos y características pendientes. |
| Expedientes de terceros | Revisar ayudas denegadas de instalaciones ajenas e intentar recuperar el expediente cuando sea viable | Comisión negociable y acordada previamente en cada caso; no publicar tarifa ni condición universal de cobro. Sin garantía de éxito. |
| Proyectos | 10 kWp y 48 kWh en las instalaciones aportadas; Ermua trifásica | No deducir otras características o mediciones. |
| Eskoriatza | Dos instalaciones: prefijos originales `16-` y `16W-` / `16W` | Mantener fotos correctamente agrupadas. |
| Fotografías | Propias y autorizadas por el usuario; conversión determinista a WebP y eliminación de originales tras verificar | Sin IA; originales recuperables en Git. |
| Climatización | **Diferida expresamente** | No crear página ni añadirla a servicios por aparecer en un flier. |

## 2. Completado en la actualización actual

- [x] Nueva portada con Eguzki Hotz, propuesta estándar y flujo comercial aprobado.
- [x] Tema azul claro y logo vigente adaptado a la cabecera.
- [x] Documentar la decisión de conservar el logo actual y los estilos vigentes en [el manual corporativo 1.1](docs/corporate_identity.md); propuestas A/B archivadas como no adoptadas. Sin cambios en CSS, web o imágenes en esta revisión.
- [x] Cobertura comercial Euskadi; sede conservada.
- [x] Servicios en Inicio: fotovoltaica/baterías, backup, cargadores VE, ayudas, revisión de expedientes y legalización/excedentes.
- [x] Noticia de Eguzki Hotz con enlace oficial, fecha y cautelas de elegibilidad.
- [x] Resaltado visual de Eguzki Hotz en las siete páginas, acceso desde menú, metadatos reforzados y preguntas contextuales; sin repetición artificial ni garantía de posicionamiento.
- [x] Seis páginas locales de proyectos:
  - `/proyectos/durango/`
  - `/proyectos/ermua/`
  - `/proyectos/eskoriatza/` — dos instalaciones en una misma página.
  - `/proyectos/mallabia/`
  - `/proyectos/maruri-jatabe/`
  - `/proyectos/plentzia/`
- [x] Conversión y renombrado de 38 fotografías; orientación corregida y metadatos retirados.
- [x] Eliminación de los originales convertidos de las carpetas de trabajo. Sin variantes duplicadas por resolución.
- [x] HTML estático con contenido visible sin JavaScript en las siete páginas.
- [x] Títulos, descripciones, canónicas, Open Graph y enlaces internos.
- [x] JSON-LD `LocalBusiness` y `WebPage`; `BreadcrumbList` en páginas locales. No confundir con validación externa completa de Schema.org.
- [x] Sitemap con siete URLs y `robots.txt` actualizado.
- [x] Menú móvil, galerías ampliables y página 404 sin redirección automática.
- [x] Comprobaciones locales de enlaces, anclas, metadatos, JSON-LD sintáctico e imágenes.
- [x] Pruebas anteriores en Chromium a 390, 768 y 1440 px; menú y galería. Evidencia descrita en `docs/ACTUALIZACION-2027.md`.
- [x] `npm test` correcto en la revisión de mejoras internas; estado posterior a incorporar el visor de borradores documentado en P1-05.
- [x] Commit de respaldo `58a371d` y actualización `abb51bd`, según el cierre de la implementación anterior; no se han vuelto a consultar con Git en esta revisión documental.

**Límite:** no se ha verificado aquí la versión en producción ni su indexación. Los proyectos actuales son páginas locales con datos básicos, no fichas técnicas completas con producción, garantías o rendimientos medidos.

## 3. P0 — Cierre antes de publicar

### P0-01 — Datos legales y privacidad

- [?] Recoger razón social, NIF, responsable del tratamiento y datos legales necesarios.
- [ ] Preparar aviso legal y política de privacidad con revisión adecuada y enlaces visibles.
- [ ] Revisar qué datos recoge el formulario, finalidad, tratamiento por Formspree y condiciones aplicables.
- [ ] Inventariar cookies, almacenamiento e integraciones reales antes de decidir si hace falta gestión de consentimiento; no instalar un banner por defecto.

**Aceptación:** textos basados en datos reales, accesibles desde el pie/formulario y coherentes con el tratamiento efectivo. No se ha realizado una auditoría jurídica.

### P0-02 — Validar la captación real

- [?] Acordar un envío de prueba y quién comprueba su recepción.
- [ ] Probar el formulario y la recepción del correo con datos ficticios autorizados.
- [ ] Verificar confirmación y errores del proveedor; mejorar el feedback si resulta insuficiente.
- [ ] Probar enlaces de teléfono, correo y WhatsApp desde móvil.
- [x] Confirmar que la comisión por expedientes denegados es negociable; comunicar condiciones mediante acuerdo previo en cada caso, sin tarifa ni éxito garantizado.

**Aceptación:** el contacto llega a la empresa, el usuario conoce el resultado y se distinguen solicitud propia gratuita y servicio documental con comisión. No enviar expedientes personales mediante el formulario público.

### P0-03 — Revisión de contenido y publicación autorizada

- [ ] Comprobar otra vez el estado de Eguzki Hotz en la fuente oficial antes del despliegue.
- [ ] Validar contenido visible, imágenes, direcciones y propuesta comercial con el responsable.
- [?] Confirmar plataforma de producción y procedimiento de despliegue/rollback.
- [ ] Publicar solo con permiso; comprobar HTTPS, dominio, siete URLs, recursos, formulario, sitemap y 404 en el alojamiento real.

**Aceptación:** la versión publicada coincide con la aprobada. Revisar cómo se sirven las rutas `/proyectos/.../` en el alojamiento elegido, no solo en el servidor local.

## 4. P1 — Próxima implementación propuesta, pendiente de aprobación

### P1-01 — Páginas propias de servicios

Ya hay tarjetas en Inicio, pero no existen páginas de servicio. Primera tanda propuesta:

- [ ] `/servicios/instalaciones-fotovoltaicas/`
- [ ] `/servicios/baterias-almacenamiento/`
- [ ] `/servicios/backup-energetico/`
- [ ] `/servicios/cargadores-vehiculo-electrico/`
- [ ] `/servicios/subvenciones/` — distinguir solicitud propia y revisión documental de terceros.

No crear automáticamente páginas para comunidades, mantenimiento o segmentos sin confirmar alcance y contenido. La legalización puede explicarse dentro del servicio fotovoltaico antes de decidir una URL independiente.

**Aceptación:** contenido específico, alcance y límites, caso relacionado, contacto, metadatos, enlaces internos, sitemap y marcado `Service` coherente. No duplicar textos entre páginas ni crear una segunda página equivalente de «energía solar».

### P1-02 — FAQ y explicación técnica del backup

- [x] Confirmar conmutación manual.
- [?] Documentar procedimiento y tiempo de transferencia por solución.
- [?] Precisar circuitos respaldados, potencia disponible y límites de arranque.
- [?] Confirmar comportamiento con batería agotada, baja producción solar y capacidad de arranque en negro según equipo.
- [ ] Redactar FAQ visible: apagón, diferencia entre kW/kWh, cargas, autonomía condicionada, ampliación y proceso de ayudas.
- [ ] Añadir esquema técnico solo después de validar la arquitectura instalada.

**Aceptación:** no prometer «sin interrupción», respaldo total ni un número universal de horas. Si se añade `FAQPage`, las respuestas deben existir en la página; no prometer resultados enriquecidos.

### P1-03 — Ampliar proyectos con evidencias

- [?] Marcas/modelos, número de módulos, capacidad nominal/útil, fechas y tipología por instalación.
- [?] Potencia de backup y circuitos respaldados por caso.
- [?] Producción y ahorros medidos o estimados, con periodo, fuente y metodología, si se desean publicar.
- [ ] Mejorar los textos alternativos actuales, que son principalmente localidad y número, con descripciones técnicas de lo visible.
- [ ] Añadir pies de foto útiles e `ImageObject` cuando los metadatos estén preparados.
- [ ] Enlazar cada caso con su servicio correspondiente.
- [ ] Valorar URL independiente para cada instalación de Eskoriatza **solo si hay contenido suficiente**; mantener la URL actual y planificar enlaces/redirecciones si se cambia.

**Aceptación:** cada proyecto aporta información propia; no presentar una estimación como medición ni publicar domicilios particulares o documentos de clientes.

### P1-04 — Confianza y empresa

- [?] Confirmar razón social, experiencia demostrable, equipo, acreditaciones, fabricantes y garantías exactas.
- [ ] Crear `/empresa/` cuando haya información publicable suficiente.
- [ ] Explicar posventa y proceso de incidencias con compromisos reales.
- [x] Retirar campos heredados sin uso de JSON con «más de 10 años», «Tier1» y «máximas garantías». No se han convertido esas afirmaciones en hechos verificados.

**Aceptación:** no reciclar la nota histórica sobre Deye, Felicity, S&P o Dun & Bradstreet sin comprobar fuente primaria, fecha, clasificación y alcance. «Primeras marcas» aprobado comercialmente no demuestra pertenencia a una clasificación concreta.

### P1-05 — Mantenibilidad y pruebas

- [x] Unificar dominio, contacto, marca, direcciones, propuesta, proceso y localidades en configuración compartida; el generador deriva enlaces y Schema de esos datos.
- [x] Evitar que cambios en configuración queden sin reflejar porque la plantilla utiliza valores fijos.
- [x] Sustituir recuentos fijos por validación dinámica de páginas, sitemap, manifiesto y grupos de instalación.
- [x] Comprobar títulos y descripciones no vacíos/duplicados, coherencia de contacto/Schema, atributos de imágenes, enlaces/anclas y sintaxis de URLs externas.
- [ ] Excluir `drafts/` del descubrimiento de páginas públicas en `scripts/check-site.py` y añadir una prueba de regresión: el visor local de marca, marcado `noindex`, no es una página del sitemap. Corregir por separado, sin añadir metadatos públicos al borrador para sortear el fallo.
- [ ] Completar auditoría de accesibilidad y comprobación de disponibilidad real de enlaces externos; las pruebas actuales son locales y no envían peticiones externas.
- [x] Preparar incorporación incremental segura de nuevas fotos y recuperación ante conversiones parciales, sin sobrescribir ni perder imágenes.
- [x] Retirar JS/CSS legado, su configuración `es.site.json` y campos heredados sin uso, tras comprobar referencias.
- [ ] Revisar material gráfico antiguo sin uso antes de eliminarlo; no se han borrado imágenes preexistentes en esta mejora.

**Aceptación:** misma salida visible para los datos actuales, regeneración reproducible y nuevas páginas/fotos sin romper pruebas por recuentos fijos. No convertir esta tarea en una migración de plataforma.

**Comprobación al documentar la identidad 1.1 — 11/11/2026:** las 17 pruebas unitarias pasan y la validación de las siete páginas públicas pasa sobre una copia temporal sin borradores. `npm test` desde la raíz falla porque incluye `drafts/brand_evolution/index.html` como página pública y exige una descripción. Se ha comprobado que el visor anterior ya carecía de descripción y canónica; no es una regresión del cambio documental. El comprobador y la web no se modifican en esta revisión.

## 5. P2 — Medición y crecimiento editorial

- [?] Confirmar acceso a Search Console y Bing Webmaster Tools; no asumir que no existen cuentas.
- [ ] Tras publicar, revisar envío del sitemap, indexación y canónicas elegidas.
- [?] Acordar métricas: contactos cualificados por servicio/localidad y consultas de búsqueda; evitar datos personales innecesarios.
- [ ] Medir rendimiento real y accesibilidad; no confundir ausencia de desbordamiento con una auditoría completa ni con buenos Core Web Vitals medidos.
- [ ] Definir responsable y fecha de revisión periódica de ayudas y contenidos fechados.
- [ ] Preparar artículos/guías con fuentes primarias y revisión técnica cuando los servicios y casos estén documentados.

## 6. Diferido o descartado del alcance actual

| Propuesta antigua | Estado actual |
|---|---|
| Climatización / aire acondicionado | Diferida expresamente por el usuario. |
| Cuenca y Motilla como páginas comerciales de instalación | Fuera del enfoque actual. Conservar sede, no ampliar cobertura. |
| Páginas para Bilbao, Vitoria-Gasteiz, Donostia, Eibar, Arrasate o Amorebieta | No aprobadas. Exigir contenido y evidencia suficientes antes de añadir URLs. |
| `/zonas/` para municipios que ya tienen página de proyecto | No crear por defecto; justificar intención y contenido diferentes. |
| Multiplicar servicio × municipio automáticamente | Descartado como estrategia por defecto. |
| WordPress/CMS | Sin necesidad ni decisión aprobada; mantener arquitectura estática actual. |
| Mantenimiento y comunidades como servicios independientes | Alcance pendiente de confirmar. |
| Cifras de instalaciones, años, producción, ahorros, testimonios y garantías | No publicar datos nuevos sin evidencias y autorización. |
| Marcado `Product`, `Review`, `Article` y similares | Solo si hay contenido real del tipo correspondiente. No son tareas obligatorias por sí mismas. |
| `llms.txt` y promesas de posicionamiento en IA | No forman parte del plan aprobado. Priorizar contenido rastreable y contrastado, sin garantías de visibilidad. |

## 7. Secuencia propuesta para la próxima revisión

1. Resolver P0: datos legales, prueba de contacto y preparación de publicación.
2. Recoger especificaciones de backup adicionales al conmutador manual; mantener comisión negociable mediante acuerdo previo.
3. Aprobar un plan acotado para páginas de servicios + FAQ, reutilizando las seis páginas locales existentes.
4. Enriquecer proyectos y empresa con datos reales.
5. Mejorar mantenibilidad y ampliar las pruebas al introducir páginas nuevas.
6. Medir después de publicar y ampliar según necesidades comprobadas.

**Preguntas pendientes prioritarias:**

1. ¿Qué razón social y NIF deben aparecer y quién valida privacidad/aviso legal?
2. Con conmutador manual confirmado, ¿qué circuitos quedan respaldados normalmente y qué procedimiento se entrega al cliente?
3. Comisión negociable confirmada: documentar condiciones en cada presupuesto, sin establecer una regla de cobro universal.
4. ¿Quién comprueba el correo del formulario y qué alojamiento se usará para publicar?

## 8. Referencias de trabajo

- [Cierre de la actualización](docs/ACTUALIZACION-2027.md).
- [TODO anterior archivado](docs/TODO-historico-2026-09.md): conservar como histórico, no como fuente de hechos verificados.
- Generación: `python3 scripts/build-site.py` / `npm run build`.
- Pruebas: `python3 scripts/check-site.py` / `npm test`.
- Configuración: `assets/config/`; composición y parte del contenido: `scripts/build-site.py`.

Actualización de mejoras internas autorizada el 11/11/2026: configuración compartida, pruebas extensibles e importación incremental recuperable. Diseño y URLs conservados. Se incorporan únicamente las aclaraciones comerciales de conmutador manual y comisión negociable.
