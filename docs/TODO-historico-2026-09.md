> ARCHIVO HISTÓRICO — sustituido por `/TODO.md` el 11/11/2026.
> Contiene propuestas y afirmaciones sin verificar; no usar como estado actual ni autorización de publicación. Las notas sobre Tier 1, fabricantes, rankings y SEO requieren fuentes primarias antes de reutilizarse.

# TODO — Evolución SEO y propuesta de valor de Foralum Solar

> Estado: propuesta pendiente de una revisión guiada con la empresa.  
> Objetivo: convertir la resiliencia, el almacenamiento y el respaldo energético en una propuesta de valor verificable, sin publicar cifras, prestaciones ni afirmaciones que no hayan sido confirmadas.

## Cómo usar este documento en la próxima revisión

La próxima revisión **no debe comenzar implementando páginas**. Primero se realizará una conversación estructurada con una persona responsable de Foralum Solar para recopilar datos reales, fuentes y autorización de publicación. Después se presentará un plan de implementación concreto para su aprobación.

Reglas de esa conversación:

1. Tratar los datos que ya aparecen en la web como datos **existentes en el repositorio**, no como hechos independientemente verificados.
2. Preguntar por bloques, resumir las respuestas y pedir confirmación antes de pasar al bloque siguiente.
3. No inventar cifras, marcas, garantías, certificaciones, ubicaciones, ahorros, autonomías ni características de instalaciones.
4. Registrar para cada afirmación: valor, fuente, responsable que la confirma, fecha de verificación y permiso para publicarla.
5. Separar claramente:
   - dato verificable;
   - estimación con metodología;
   - mensaje comercial aprobado;
   - dato pendiente o no publicable.
6. No publicar datos personales de clientes ni ubicaciones precisas sin consentimiento. Las fotografías también deben tener permiso de uso.
7. Al terminar la toma de datos, entregar un plan con URLs, contenidos, archivos afectados, dependencias, criterios de aceptación y orden de ejecución. **Esperar aprobación antes de modificar la web.**

### Leyenda de seguimiento

- `[ ]` Pendiente.
- `[?]` Bloqueado hasta obtener o validar datos reales.
- `[x]` Terminado y validado.

---

## 0. Punto de partida localizado en el repositorio

Estos datos ya están escritos en `assets/config/*.json`, pero deben ser confirmados por la empresa antes de reutilizarlos como prueba pública:

- Marca: **Foralum Solar**.
- Cobertura declarada: **Euskadi y Cuenca**.
- Sede declarada: **Ronda Sur 29, 16200 Motilla del Palancar (Cuenca)**.
- Delegación declarada: **Bista-Eder Kalea 10, 20600 Eibar**.
- Experiencia declarada: **más de 10 años**.
- Servicios visibles actualmente: instalaciones fotovoltaicas y gestión de subvenciones EVE/IDAE.
- Segmentos visibles: residencial, industrial y administraciones públicas.
- Mensajes actuales: componentes/proveedores Tier 1, máximas garantías y proyectos llave en mano con legalización.
- Proyectos residenciales etiquetados en Mallabia, Arrasate, Plentzia, Motilla del Palancar, Buenache de Alarcón y Valverde de Júcar.
- Proyecto industrial identificado como Agme, además de proyectos de administraciones públicas sin localidad ni ficha técnica visible.
- Arquitectura actual: sitio estático de una sola página; el contenido se carga desde JSON y el sitemap solo contiene la portada.

`[?]` Confirmar cada punto, corregir lo que corresponda e identificar la fuente que permite publicarlo.

---

## 1. Conversación de descubrimiento y validación (prioridad P0)

### Bloque A — Identidad, experiencia y cobertura

- `[ ]` Razón social, NIF y datos que deban figurar en el aviso legal.
- `[ ]` Año de inicio de actividad y cómo se justifican los “más de 10 años”.
- `[ ]` Número total de instalaciones terminadas, periodo contabilizado y fuente.
- `[ ]` Potencia fotovoltaica total instalada (kWp/MWp), periodo y fuente.
- `[ ]` Capacidad de almacenamiento total instalada (kWh/MWh), si se mide.
- `[ ]` Composición del equipo técnico, funciones, titulaciones y acreditaciones publicables.
- `[ ]` Certificaciones, carnés profesionales, seguros u homologaciones que puedan demostrarse.
- `[ ]` Ámbito real de trabajo: municipios, provincias y límites de desplazamiento.
- `[ ]` Confirmar sedes/delegaciones, horarios y áreas atendidas desde cada una.

### Bloque B — Servicios realmente prestados

Confirmar si Foralum Solar ofrece hoy cada servicio, a qué clientes y en qué zonas:

- `[ ]` Instalación solar para viviendas.
- `[ ]` Instalaciones industriales.
- `[ ]` Comunidades de propietarios.
- `[ ]` Baterías de almacenamiento.
- `[ ]` Sistemas de respaldo y conmutación automática.
- `[ ]` Cargadores para vehículo eléctrico.
- `[ ]` Mantenimiento preventivo/correctivo y monitorización.
- `[ ]` Legalización y tramitación.
- `[ ]` Gestión de subvenciones.

Para cada servicio recoger: alcance, exclusiones, proceso, plazo habitual expresado como rango, zona, garantías, fabricantes, preguntas frecuentes y llamada a la acción.

### Bloque C — Respaldo energético (información crítica)

- `[ ]` Porcentaje o número real de instalaciones recientes que incorporan batería y backup, indicando el periodo medido.
- `[ ]` Tipos de arquitectura instalados: salida EPS/backup, cuadro de cargas críticas, respaldo parcial o total y equipos de conmutación.
- `[ ]` Tiempo de conmutación según cada solución; no usar “sin interrupción” salvo que la especificación técnica lo garantice.
- `[ ]` Qué circuitos se respaldan normalmente y cómo se dimensionan.
- `[ ]` Comportamiento durante un corte de red de día, de noche, con batería agotada y con producción solar insuficiente.
- `[ ]` Posibilidad real de arranque en negro (*black start*) y restricciones por equipo.
- `[ ]` Potencia máxima disponible en modo backup y limitaciones de cargas de arranque.
- `[ ]` Criterio para calcular autonomía: capacidad útil, consumo crítico, reserva, potencia solar disponible y degradación.
- `[ ]` Opciones de ampliación futura de baterías y sus condiciones de compatibilidad.
- `[ ]` Casos reales que demuestren funcionamiento durante cortes, con permiso para publicarlos.

**Criterio editorial obligatorio:** explicar que una instalación convencional conectada a red suele desconectarse por seguridad cuando falla la red. Solo se prometerá continuidad cuando la instalación incluya los equipos, configuración y circuitos de respaldo adecuados.

### Bloque D — Fabricantes, Tier 1 y garantías

- `[ ]` Marcas y modelos instalados actualmente: módulos, inversores, baterías, protecciones, backup y cargadores.
- `[ ]` Criterio técnico de selección de cada fabricante.
- `[ ]` Documento y fecha de la clasificación Tier 1 utilizada, y a qué componente/empresa se aplica.
- `[ ]` Garantías exactas: producto, rendimiento, instalación, batería/ciclos y condiciones/exclusiones.
- `[ ]` Servicio posventa, tiempos objetivo de respuesta y proceso de incidencias.

Texto propuesto, pendiente de validación jurídica y documental:

> Trabajamos exclusivamente con fabricantes Tier 1, seleccionados por su bancabilidad y solidez financiera según clasificaciones independientes del sector fotovoltaico, complementadas por las principales agencias internacionales de calificación crediticia.

`[?]` No publicar “exclusivamente”, ni asociar de forma genérica Tier 1 con calidad del producto o con Standard & Poor’s, hasta demostrar que el texto describe fielmente la política real de compras.

### Bloque E — Casos de éxito y material gráfico

Seleccionar inicialmente entre 3 y 6 instalaciones representativas. Por cada caso recopilar:

- `[ ]` Tipo de cliente y ubicación publicable.
- `[ ]` Fecha y tiempo de ejecución.
- `[ ]` Potencia instalada (kWp).
- `[ ]` Número y modelo de módulos.
- `[ ]` Fabricante y modelo de inversor.
- `[ ]` Fabricante, modelo, capacidad nominal y capacidad útil de batería (kWh).
- `[ ]` Sistema de backup, potencia disponible y circuitos críticos.
- `[ ]` Producción anual: medida o estimada; periodo, fuente y metodología.
- `[ ]` Autoconsumo, autosuficiencia y ahorro: medidos o estimados; periodo, tarifa/hipótesis y metodología.
- `[ ]` Fotografías originales, texto alternativo, autoría y permiso de publicación.
- `[ ]` Testimonio/reseña y consentimiento, si existe.
- `[ ]` Frase sobre continuidad de suministro, solo cuando esté acreditada.

Ejemplo condicionado a los datos del proyecto:

> La vivienda mantiene alimentación en iluminación, frigorífico, comunicaciones y otros circuitos esenciales durante un corte de suministro.

### Bloque F — SEO local

Validar actividad real, dirección/sede si existe y proyectos publicables en:

- `[ ]` Bilbao.
- `[ ]` Plentzia.
- `[ ]` Eskoriatza.
- `[ ]` Durango.
- `[ ]` Vitoria-Gasteiz.
- `[ ]` Donostia/San Sebastián.
- `[ ]` Eibar.
- `[ ]` Cuenca.
- `[ ]` Motilla del Palancar.


No crear páginas locales vacías o intercambiables. Cada página debe incluir cobertura real, servicios disponibles, al menos un caso o evidencia local cuando exista, preguntas específicas, datos de contacto coherentes y contenido propio. Si no hay evidencia suficiente, posponer la URL o crear una página de cobertura regional honesta.

### Entregable de la conversación

Crear y aprobar una matriz como esta antes de planificar la implementación:

| ID | Afirmación/dato | Valor | Tipo | Fuente | Verificado por | Fecha | Publicable | Destinos |
|---|---|---|---|---|---|---|---|---|
| EMP-001 | Años de experiencia | Pendiente | Dato verificable | Pendiente | Pendiente | Pendiente | Pendiente | Empresa, servicios |
| BCK-001 | Instalaciones con backup | Pendiente | Métrica | Pendiente | Pendiente | Pendiente | Pendiente | Inicio, backup |
| PRJ-001 | Potencia de caso real | Pendiente | Dato técnico | Memoria/ficha | Pendiente | Pendiente | Pendiente | Proyecto, localidad |

---

## 2. Arquitectura de contenidos y páginas de servicio (prioridad P0)

La implementación deberá sustituir la dependencia exclusiva de secciones con anclas por páginas rastreables con URL propia, metadatos, canonical y contenido visible sin depender de una interacción.

### URLs de servicio propuestas

- `[ ]` `/servicios/placas-solares-viviendas/`
- `[ ]` `/servicios/instalaciones-fotovoltaicas-industriales/`
- `[ ]` `/servicios/comunidades-de-propietarios/`
- `[ ]` `/servicios/baterias-almacenamiento/`
- `[ ]` `/servicios/backup-energetico/` **(página prioritaria y principal diferenciador)**
- `[ ]` `/servicios/cargadores-vehiculo-electrico/`
- `[ ]` `/servicios/mantenimiento-fotovoltaico/`
- `[ ]` `/servicios/legalizacion-tramitacion/`
- `[ ]` `/servicios/subvenciones/`

Cada página tendrá, cuando los datos aprobados lo permitan:

- respuesta directa sobre qué ofrece Foralum Solar y para quién;
- problema que resuelve y escenarios de uso;
- alcance técnico, proceso y límites;
- equipos/fabricantes utilizados y criterio de selección;
- garantías exactas;
- zona de cobertura;
- caso real relacionado;
- FAQ específica;
- llamada a la acción y datos de contacto;
- título, descripción, canonical, Open Graph, breadcrumb y datos estructurados válidos.

### Página principal de backup energético

- `[ ]` Explicar instalación convencional frente a instalación preparada para cortes.
- `[ ]` Explicar detección del fallo y conmutación automática.
- `[ ]` Mostrar un esquema de red, inversor, batería y cuadro de cargas críticas.
- `[ ]` Describir comportamiento de día y de noche.
- `[ ]` Explicar capacidad (kWh), potencia (kW), consumo y autonomía sin confundirlos.
- `[ ]` Indicar qué equipos pueden mantenerse según el dimensionado.
- `[ ]` Explicar límites, seguridad y escenarios en los que el respaldo se agota.
- `[ ]` Incorporar uno o más casos reales con datos técnicos.
- `[ ]` Usar como propuesta principal solo si se valida que representa una parte significativa del trabajo actual.

Mensaje candidato, pendiente de confirmación:

> Instalamos sistemas fotovoltaicos que reducen tu factura y mantienen tu vivienda o empresa con suministro eléctrico incluso cuando la red falla.

`[?]` Ajustar el alcance (“circuitos esenciales”, “durante un tiempo determinado”, etc.) a las soluciones que Foralum Solar realmente instala.

---

## 3. Experiencia, confianza y E-E-A-T (prioridad P0)

- `[ ]` Crear una página de empresa/equipo con experiencia demostrable.
- `[ ]` Publicar métricas verificadas con fecha de corte: instalaciones, potencia y almacenamiento instalados.
- `[ ]` Presentar perfiles del equipo solo con consentimiento y credenciales comprobables.
- `[ ]` Documentar certificaciones, garantías y proceso posventa.
- `[ ]` Explicar la cobertura geográfica con sedes y zonas atendidas.
- `[ ]` Añadir autor y revisor técnico a artículos técnicos.
- `[ ]` Mostrar fecha de publicación y de última revisión.
- `[ ]` Citar fuentes primarias para normativa, ayudas, seguridad y especificaciones técnicas.
- `[ ]` Establecer revisión periódica de cifras, ayudas, fabricantes y garantías.

---

## 4. Casos de éxito estructurados (prioridad P1)

- `[ ]` Crear una URL por proyecto publicable: `/proyectos/{localidad}-{tipo-o-identificador}/`.
- `[ ]` Convertir las galerías actuales en fichas de instalación, agrupando fotos que pertenezcan al mismo proyecto.
- `[ ]` Aplicar un modelo común con los campos del Bloque E.
- `[ ]` Distinguir visualmente datos medidos de estimaciones.
- `[ ]` Relacionar cada caso con su servicio y página local.
- `[ ]` Incorporar comparativas o gráficas solo si existen series fiables y permiso de publicación.
- `[ ]` Añadir `ImageObject` a imágenes propias con metadatos suficientes.

---

## 5. SEO local (prioridad P1)

URLs candidatas, condicionadas a la validación del Bloque F:

- `[ ]` `/zonas/bilbao/`
- `[ ]` `/zonas/vitoria-gasteiz/`
- `[ ]` `/zonas/donostia-san-sebastian/`
- `[ ]` `/zonas/eibar/`
- `[ ]` `/zonas/cuenca/`
- `[ ]` `/zonas/motilla-del-palancar/`

Cada página debe responder con datos concretos: servicios disponibles, radio de actuación, proyecto(s) real(es), particularidades relevantes, proceso de visita/estudio y contacto. Mantener nombre, dirección y teléfono coherentes con los perfiles oficiales de la empresa.

---

## 6. FAQ basada en preguntas reales (prioridad P1)

Crear una FAQ general y FAQs contextuales, evitando repetir respuestas idénticas en todas las URLs:

- `[ ]` ¿Qué ocurre si hay un apagón?
- `[ ]` ¿Mi instalación sigue funcionando si se corta la luz?
- `[ ]` ¿Necesito baterías para tener respaldo?
- `[ ]` ¿Qué diferencia hay entre autoconsumo y backup?
- `[ ]` ¿Cuánto dura una batería durante un corte?
- `[ ]` ¿Qué equipos siguen funcionando?
- `[ ]` ¿Se conmuta automáticamente?
- `[ ]` ¿Puedo ampliar la batería más adelante?

Las respuestas sobre autonomía y equipos serán condicionales y explicarán las variables del cálculo; no ofrecerán duraciones universales.

`[ ]` Complementar esta lista con preguntas anonimizadas procedentes de llamadas, correo, WhatsApp y visitas comerciales, sin copiar datos personales.

---

## 7. Blog orientado a intención de búsqueda (prioridad P2)

Sustituir el enfoque de “noticias” genéricas por una biblioteca técnica útil, manteniendo una zona separada para convocatorias que caducan.

- `[ ]` Qué ocurrió durante un gran apagón eléctrico en España y qué soluciones reducen el riesgo de quedarse sin suministro.
- `[ ]` Cómo funciona un sistema fotovoltaico con backup.
- `[ ]` ¿Merece la pena instalar baterías en 2026?
- `[ ]` Diferencias entre un inversor híbrido y uno convencional.
- `[ ]` ¿Cuánto dura una batería doméstica?
- `[ ]` Qué significa que un fabricante sea Tier 1.
- `[ ]` Cómo dimensionar una batería para una vivienda.

Requisitos editoriales:

- verificar acontecimientos, normativa, convocatorias y cifras con fuentes primarias actuales;
- no explotar un apagón con afirmaciones alarmistas ni prometer independencia total;
- incluir autor/revisor, fechas, fuentes, ejemplos calculados y límites;
- actualizar o retirar contenido marcado por año cuando deje de ser vigente;
- enlazar cada artículo con el servicio y caso real pertinentes.

---

## 8. Datos estructurados Schema.org (prioridad P1)

Implementar JSON-LD a partir de la misma fuente de datos aprobada que alimenta el contenido visible:

- `[ ]` `Organization` para la entidad.
- `[ ]` `LocalBusiness` solo con sedes y datos reales; definir el subtipo y `areaServed` con precisión.
- `[ ]` `Service` en páginas de servicio.
- `[ ]` `Product` únicamente si se publican productos/ofertas concretos; no sustituir `Service` por `Product` sin motivo.
- `[ ]` `FAQPage` donde las preguntas y respuestas sean visibles en esa misma página.
- `[ ]` `Review` solo para reseñas auténticas, autorizadas y visibles; comprobar además la elegibilidad de resultados enriquecidos.
- `[ ]` `Article`/`BlogPosting` en artículos.
- `[ ]` `BreadcrumbList` en páginas interiores.
- `[ ]` `ImageObject` para imágenes propias con URL, dimensiones, descripción y derechos cuando proceda.

Criterios de aceptación:

- no marcar contenido que el usuario no puede ver;
- no duplicar entidades contradictorias;
- usar URLs absolutas e identificadores `@id` estables;
- validar sintaxis y coherencia semántica antes de publicar;
- asumir que el marcado ayuda a comprender el contenido, pero no garantiza resultados enriquecidos.

---

## 9. Optimización para buscadores e interfaces de IA (prioridad P1)

Cada página relevante debe contestar, con frases directas y datos aprobados:

- `[ ]` ¿Qué hace Foralum Solar?
- `[ ]` ¿En qué provincias y municipios trabaja?
- `[ ]` ¿Qué marcas y modelos instala, y con qué criterio?
- `[ ]` ¿Qué garantías ofrece exactamente?
- `[ ]` ¿Qué es un sistema de backup?
- `[ ]` ¿Cómo se comporta la instalación durante un apagón?
- `[ ]` ¿Qué fabricantes utiliza y por qué?

Además:

- `[ ]` Mantener denominaciones, cifras y áreas de servicio consistentes en todas las páginas.
- `[ ]` Utilizar encabezados descriptivos, definiciones breves, tablas técnicas y FAQs legibles.
- `[ ]` Enlazar entidad, servicios, ubicaciones, autores y proyectos de forma explícita.
- `[ ]` Ofrecer HTML semántico rastreable; no depender solo de texto inyectado en el navegador si ello impide una indexación fiable.
- `[ ]` Crear sitemap con todas las URLs canónicas y actualizar `robots.txt` cuando proceda.

---

## 10. Orden recomendado de implementación

### Fase 1 — Datos y diseño del plan

- `[ ]` Completar los bloques A–F de la conversación.
- `[ ]` Aprobar la matriz de evidencias y los mensajes comerciales.
- `[ ]` Definir arquitectura técnica para múltiples URLs en el actual sitio estático.
- `[ ]` Entregar inventario de URLs, redirecciones si fueran necesarias, modelos de contenido y plan de medición.
- `[ ]` Obtener aprobación expresa del plan.

### Fase 2 — Base técnica y propuesta principal

- `[ ]` Implementar plantillas/estructura de páginas, metadatos, navegación, breadcrumbs y sitemap.
- `[ ]` Implementar la página de backup energético.
- `[ ]` Implementar viviendas, industria y baterías.
- `[ ]` Actualizar la portada con independencia energética solo con el mensaje validado.
- `[ ]` Publicar página de empresa/experiencia con datos demostrables.

### Fase 3 — Evidencia y captación local

- `[ ]` Publicar los primeros casos de éxito técnicos.
- `[ ]` Publicar el resto de servicios confirmados.
- `[ ]` Publicar páginas locales que tengan contenido y evidencia suficientes.
- `[ ]` Añadir FAQs y datos estructurados correspondientes.

### Fase 4 — Autoridad temática

- `[ ]` Publicar el primer grupo de artículos técnicos.
- `[ ]` Establecer calendario de revisión, no solo de publicación.
- `[ ]` Ampliar casos, localidades y FAQs según consultas y proyectos reales.

### Fase 5 — Validación

- `[ ]` Revisar exactitud técnica, legal, ortográfica y comercial.
- `[ ]` Validar HTML, accesibilidad, enlaces, canonical, sitemap y JSON-LD.
- `[ ]` Comprobar diseño responsive, rendimiento e indexabilidad.
- `[ ]` Medir formularios/contactos, consultas orgánicas y rendimiento por servicio/localidad sin recopilar datos innecesarios.
- `[ ]` Registrar fecha y responsable de la próxima revisión de contenidos.

---

## 11. Criterios globales para considerar terminado el proyecto

- Todos los datos comerciales y técnicos publicados están aprobados y tienen fuente.
- La portada y la página de backup describen con precisión qué permanece alimentado, bajo qué condiciones y con qué límites.
- Cada servicio real dispone de una URL única, contenido útil, metadatos, enlaces internos y llamada a la acción.
- Los casos de éxito diferencian mediciones de estimaciones y cuentan con permisos de publicación.
- No existe ninguna página local creada únicamente cambiando el nombre del municipio.
- Las garantías, Tier 1, ayudas y cifras llevan el alcance y contexto necesarios.
- El sitemap contiene todas las páginas canónicas publicables.
- Los datos estructurados coinciden con el contenido visible y pasan validación.
- La web responde de forma directa y consistente a las preguntas de clientes, buscadores e interfaces de IA.
- Se han definido indicadores de resultado y una fecha de revisión posterior.

## 12. Indicadores a acordar antes de publicar

- Solicitudes cualificadas por servicio y localidad.
- Solicitudes relacionadas con batería/backup.
- Conversión de páginas de servicio a contacto.
- Consultas de búsqueda no asociadas a marca.
- Visibilidad e indexación de nuevas URLs.
- Interacción con casos de éxito y FAQs.
- Calidad del lead (tipo de cliente, zona y servicio), sin almacenar más datos personales de los necesarios.

---

## Inicio sugerido para la próxima conversación

Comenzar por estas preguntas, en este orden:

1. ¿Qué persona de Foralum Solar validará los datos técnicos y comerciales y qué información autoriza a publicar?
2. De las nueve líneas de servicio propuestas, ¿cuáles se prestan actualmente y en qué zonas y segmentos?
3. En los últimos 12 meses, ¿cuántas instalaciones incluyeron batería y cuántas un sistema de backup operativo? ¿De qué registro sale la cifra?
4. ¿El backup que se instala suele alimentar toda la instalación o un cuadro de circuitos críticos? ¿Qué marcas/modelos y límites son habituales?
5. ¿Qué tres proyectos pueden documentarse primero con memoria técnica, producción/estimación y fotografías autorizadas?
6. ¿Qué cifras de experiencia, instalaciones, potencia y equipo pueden demostrarse y publicarse?
7. ¿Qué fabricantes, garantías y clasificación Tier 1 pueden respaldarse documentalmente?
8. ¿En cuáles de las seis localidades objetivo existen trabajos reales que puedan mostrarse?

Tras recibir las respuestas, devolver un resumen de **confirmado / pendiente / no publicable / contradicciones**, pedir validación y solo entonces preparar el plan técnico definitivo.


---

Nota: Deye es considerado un fabricante de inversores de primer nivel. De hecho, ha sido incluido en la lista inaugural de empresas de tecnología limpia Tier 1 de S&P Global.Por su parte, Felicity Solar ha obtenido la calificación más alta Tier 1 (Excellent) en el ranking ESG (factores ambientales, sociales y de gobernanza) otorgada por Dun & Bradstreet.


-----------
acutalización 29/09/26
Sí. Con ese objetivo, yo cambiaría el planteamiento de la web bastante. Ahora mismo Foralum Solar funciona básicamente como una **landing de una página**, con fotovoltaica, proyectos y contacto agrupados en la portada. ([Foralum Solar][1]) El propio TODO ya detectaba este problema y proponía pasar a URLs rastreables independientes. 

## 1. La arquitectura sería la mejora principal

No crearía simplemente una página por cada combinación de palabra clave y municipio. Haría tres niveles:

| Nivel                | Ejemplos                                            |
| -------------------- | --------------------------------------------------- |
| **Servicios**        | `/servicios/placas-solares/`                        |
|                      | `/servicios/cargadores-vehiculo-electrico/`         |
|                      | `/servicios/aire-acondicionado/`                    |
| **Zonas**            | `/zonas/durango/`                                   |
|                      | `/zonas/amorebieta/`                                |
|                      | `/zonas/plentzia/`                                  |
|                      | `/zonas/eibar/`                                     |
|                      | `/zonas/eskoriatza/`                                |
|                      | `/zonas/arrasate/`                                  |
| **Proyectos reales** | `/proyectos/instalacion-fotovoltaica-plentzia-.../` |

Y relacionaría los tres tipos entre sí:

**Servicio → localidad → proyecto real**

Por ejemplo:

`Placas solares → Plentzia → instalación real realizada en Plentzia`

Eso proporciona mucha más señal que una página que simplemente diga veinte veces “placas solares en Plentzia”.

## 2. Reorganizaría las cuatro líneas comerciales

Hay una pequeña corrección semántica que haría desde el principio.

**“Energía solar” e “instalaciones fotovoltaicas” se solapan mucho.** No crearía dos páginas comerciales prácticamente iguales porque podrían competir entre ellas.

Lo plantearía así:

| Intención                                               | Página principal                                                       |
| ------------------------------------------------------- | ---------------------------------------------------------------------- |
| placas solares / instalación fotovoltaica / autoconsumo | **Instalaciones fotovoltaicas**                                        |
| energía solar / autoconsumo solar / cómo funciona       | contenido informativo + página de fotovoltaica                         |
| cargador coche eléctrico / punto recarga                | **Instalación de cargadores VE**                                       |
| aire acondicionado                                      | **Instalación de aire acondicionado**, si ese es realmente el servicio |

Esto permite atacar muchas búsquedas desde una misma página bien construida sin crear contenido duplicado.

## 3. SEO local: aquí hay mucho potencial

Las localidades que propones tienen sentido como **clusters locales**, pero las páginas deben ser reales.

Por ejemplo `/zonas/plentzia/` debería explicar qué servicios prestáis allí, cómo trabajáis, zona cubierta, fotografías, instalación realizada, tipología de vivienda, preguntas habituales y contacto.

Esto es precisamente lo que ya habíamos establecido en el TODO: evitar páginas locales intercambiables donde únicamente cambia el nombre del municipio. 

Además, ya tenéis materia prima. La web actual menciona proyectos en **Amorebieta, Arrasate y Plentzia**, y una delegación en **Eibar**. ([Foralum Solar][1]) Esas localidades son especialmente interesantes para empezar porque hay una relación demostrable con la empresa.

Durango y Eskoriatza las desarrollaría cuando podamos aportar contenido/evidencia específica.

## 4. Convertir los proyectos en la gran ventaja SEO

Aquí creo que está una de las mayores oportunidades de Foralum.

Actualmente se muestran fotografías y localidades. ([Foralum Solar][1])

En vez de una galería:

> Proyecto residencial — Plentzia

haría una ficha real:

**Instalación fotovoltaica residencial en Plentzia**

Con potencia, número de paneles, inversor, batería si existe, tipo de cubierta, dificultad del proyecto, producción estimada/real, fotografías propias, fecha y servicio realizado.

Eso genera simultáneamente señales sobre:

**Foralum + fotovoltaica + Plentzia + instalación real.**

Y proporciona material muy bueno para Google, Bing y sistemas de IA.

El TODO ya contempla precisamente convertir las galerías actuales en casos técnicos estructurados. 

## 5. Para IAs: no haría un “SEO para ChatGPT” separado

En 2026 Google insiste explícitamente en que las buenas prácticas SEO continúan siendo la base para aparecer también en sus funciones generativas, y está dando especial importancia al contenido **no genérico, local, visual y con información propia**. ([Google for Developers][2])

Por tanto, diseñaría cada página para responder directamente cosas como:

> ¿Quién instala placas solares en Eibar?
> ¿Foralum Solar trabaja en Durango?
> ¿Instala cargadores de coche eléctrico?
> ¿Qué instalaciones ha realizado en Plentzia?
> ¿Qué inversores y baterías utiliza?
> ¿Qué garantías ofrece?

Datos concretos, frases claras, tablas técnicas, fotografías propias y proyectos demostrables son más importantes que escribir textos artificialmente “optimizados para IA”.

Tampoco invertiría demasiado esfuerzo en `llms.txt`: Google aclaró en junio de 2026 que **no es necesario y no afecta positiva ni negativamente al posicionamiento en Google**. ([Google for Developers][2])

## 6. Añadiría estructura semántica

Implementaría JSON-LD coherente con el contenido visible:

`Organization / LocalBusiness` → Foralum Solar y sedes
`Service` → fotovoltaica, cargadores, climatización
`BreadcrumbList` → arquitectura de navegación
`Article` → contenido técnico
`ImageObject` → fotografías propias

Google utiliza estos datos para comprender mejor las entidades y el contenido de las páginas. ([Google for Developers][3])

## 7. WordPress sí puede tener sentido

No porque WordPress posicione mejor, sino porque vuestro especialista podría gestionar fácilmente:

**Servicios · Localidades · Proyectos · Artículos · FAQs · metadatos · Schema · sitemap · redirecciones · enlaces internos**

Yo no usaría una instalación WordPress llena de plugins y page builders pesados.

Preferiría una estructura bastante controlada con tipos de contenido:

`Servicio`
`Localidad`
`Proyecto`
`Artículo`

y relaciones entre ellos.

Así un proyecto podría tener:

**Servicio:** Fotovoltaica
**Localidad:** Plentzia
**Tipo:** Residencial

y WordPress podría enlazar automáticamente las tres entidades.

## 8. Medición y SEO técnico

Configurar desde el principio Search Console, Bing Webmaster Tools y analítica; generar sitemap completo; canonical correctos; titles/descriptions únicos; URLs estables; Core Web Vitals buenos; imágenes WebP/AVIF; ALT descriptivos; breadcrumbs y enlaces internos.

Google recomienda explícitamente sitemap, Search Console, datos estructurados y buena experiencia de página/Core Web Vitals. ([Google for Developers][3])

---

### Yo propondría este mapa inicial

```text
/
├── servicios/
│   ├── instalaciones-fotovoltaicas/
│   ├── baterias-almacenamiento/
│   ├── backup-energetico/
│   ├── cargadores-vehiculo-electrico/
│   └── aire-acondicionado/
│
├── zonas/
│   ├── durango/
│   ├── amorebieta/
│   ├── plentzia/
│   ├── eibar/
│   ├── eskoriatza/
│   └── arrasate/
│
├── proyectos/
│   ├── ...
│
├── energia-solar/
│   └── artículos/guías
│
└── empresa/
```

Después, **solo donde haya suficiente evidencia y demanda**, podríamos crear páginas combinadas como:

`/zonas/eibar/placas-solares/`

No empezaría creando automáticamente las **4 × 6 = 24 páginas** producto/localidad. Eso corre el riesgo de producir páginas pobres y repetitivas.

La idea central que le trasladaría al especialista SEO sería:

> **Construir autoridad temática por servicios + autoridad local por municipios + evidencia mediante proyectos reales.**

Ese enfoque encaja muy bien con la evolución que ya habíamos definido en el TODO y me parece bastante más sólido que simplemente “pasar la landing a WordPress”.

[1]: https://foralumsolar.es/ "Foralum Solar | Especialistas en fotovoltaica (Euskadi y Cuenca)"
[2]: https://developers.google.com/search/updates?hl=es&utm_source=chatgpt.com "Últimas actualizaciones de la documentación de la Búsqueda de Google | Centro de la Búsqueda de Google  |  What's new  |  Google for Developers"
[3]: https://developers.google.com/search/docs/appearance/structured-data/local-business?utm_source=chatgpt.com "Local Business (LocalBusiness) Structured Data | Google Search Central  |  Documentation  |  Google for Developers"