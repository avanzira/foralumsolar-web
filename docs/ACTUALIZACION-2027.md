# Actualización Foralum Solar — noviembre de 2026

## Alcance

- Nuevo tema azul claro y marca derivada del logo facilitado.
- Portada con ayudas Eguzki Hotz e instalaciones previstas para 2027.
- Oferta estándar: 10 kWp y 48 kWh, sujeta al estudio del proyecto.
- Solicitud gratuita para nuestras instalaciones, decisión sin compromiso después de la aprobación.
- Anticipo → acopio → fecha acordada → aproximadamente una semana de montaje. La semana no se cuenta desde el anticipo.
- Pruebas, legalización y gestión de compensación de excedentes con plazos independientes.
- Backup con conmutador en todas nuestras instalaciones, cargador de VE y gestión documental de expedientes denegados de terceros. No se garantiza concesión ni recuperación; comisión mediante acuerdo previo.
- Seis páginas locales: Durango, Ermua (trifásica), Eskoriatza (dos instalaciones), Mallabia, Maruri-Jatabe y Plentzia.
- Se conserva sede en Motilla del Palancar y delegación en Eibar; el servicio de instalaciones se centra en Euskadi.

## Contenido y regeneración

La web es estática: los textos, navegación, metadatos y proyectos están disponibles sin ejecutar JavaScript.

```sh
python3 scripts/build-site.py
python3 scripts/check-site.py
node --check assets/js/site.js
```

También disponibles: `npm run build` y `npm test`. No hay dependencias npm de producción.

Fuentes: `assets/config/es.company.json` (contacto, marca, sedes estructuradas, propuesta y proceso), `es.local-projects.json` (localidades, grupos, capacidades y portadas), `es.services.json`, `es.news.json` (incluye fuente oficial) y `es.projects.json` (galerías industrial y pública), más `image-manifest.json`. `scripts/build-site.py` compone las páginas usando esos datos; `site_data.py` comparte modelos y resolución de referencias `{{campo.subcampo}}`. No editar únicamente el HTML generado: una regeneración lo sustituye.

Tras las mejoras internas se han retirado `assets/js/main.js`, `assets/css/styles.css` y `assets/config/es.site.json`, sin referencias desde las páginas actuales. Se usan `site.js` y `site.css`.

## Fotografías

`python3 scripts/optimize-images.py` requiere Pillow. Conversión determinista, sin IA: corrección EXIF de orientación, máximo 1600 px, WebP calidad 83, eliminación de metadatos y decodificación de comprobación. Solo se retiran originales cuando TODAS las fotos del lote han convertido correctamente. No se duplican en varias resoluciones; se conserva un WebP por fotografía.

El manifiesto relaciona los nombres originales con los nuevos y conserva dimensiones y grupos. Las 38 fotografías pasan de 52,04 MB a 5,31 MB (reducción del 89,8 %). Los originales están recuperables en el commit de respaldo previo `58a371d`. El grupo 16- es instalación 1 de Eskoriatza; 16W- / 16W es instalación 2. El nuevo logo de cabecera es un recorte determinista de la parte de marca, sin los datos de contacto incrustados.

Los fliers originales se conservan como material de marca; no se insertan como sustituto del contenido textual.

## Fuente oficial

Información verificada el 11/11/2026:
https://www.eve.eus/programa-de-ayudas/eguzki-hotz-programa-de-ayudas-a-la-generacion-electrica-para-autoconsumo-y-la-electrificacion-de-los-consumos-termicos-mediante-energias-renovables/

Convocatoria 2026; instalaciones comerciales previstas para 2027. La web evita importes y porcentajes no verificados y enlaza las bases oficiales. No se garantiza que toda la capacidad de la propuesta estándar sea subvencionable. Revisar la vigencia antes de publicar y periódicamente después.

## Recuperación y publicación

Se creó un commit previo con los archivos originales y cambios existentes. Para deshacer esta implementación, revertir el commit de actualización (no el de respaldo), después de revisar cambios locales, normalizar LF y auditar secretos. No se ha realizado push ni publicación.

El formulario conserva el endpoint Formspree existente. Las pruebas no envían consultas reales ni verifican la recepción de correos. Los enlaces de teléfono y WhatsApp son enlaces directos, no llamadas o mensajes automáticos.

No se garantiza indexación o posicionamiento. Las páginas incluyen contenido propio en HTML, metadatos, canónicas, datos estructurados, enlaces internos y sitemap.

## Validación realizada

- Build estático y comprobaciones automatizadas: 7 páginas, enlaces y anclas, un H1 por página, idioma, canónicas únicas, datos estructurados, imágenes y sitemap.
- Sintaxis JavaScript y Python comprobada.
- Chromium: siete páginas a 390, 768 y 1440 px sin desbordamiento horizontal; menú móvil, apertura de fotos, cierre con Escape y dos grupos de Eskoriatza.
- Capturas locales en `output/playwright/` (excluidas de Git).
- Auditoría de secretos y normalización LF previas a las operaciones Git.
- Sin envío real del formulario, sin push y sin despliegue.

## Mejoras internas posteriores — 11/11/2026

- Conmutación manual confirmada; comisión de revisión de ayudas negociable y acordada previamente. No se introduce una condición universal de cobro.
- Teléfono configurado una vez con formato visible: enlaces, WhatsApp y Schema derivan su representación numérica. Dirección visible y Schema parten de la misma dirección estructurada.
- Contenidos compartidos, propuesta estándar, año, proceso y localidades se mantienen en JSON; las capacidades de cada proyecto son datos históricos independientes de la propuesta comercial.
- Build/check admiten `--root` para probar sitios temporales; no se añaden páginas de prueba al sitio real.
- Pruebas sin recuentos fijos, con coherencia de metadatos, contactos y sitemap. Las URLs externas se comprueban sintácticamente, no mediante peticiones reales.
- `npm test` ejecuta comprobaciones y regresiones sin dependencias de producción. Las pruebas de imágenes se omiten explícitamente si falta Pillow; para ejecutarlas todas: `python3 -m venv /tmp/foralum-tools`, instalar `Pillow==13.0.0` en ese entorno y ejecutar `/tmp/foralum-tools/bin/python -m unittest discover -s tests -v`. También se puede usar `npm run test:images` con un Python que tenga Pillow; ese comando falla si falta la dependencia.

### Nuevas fotografías

1. Añadir originales a la carpeta configurada de cada localidad. En una carpeta con varias instalaciones, utilizar los prefijos definidos en `source_group_prefixes` (Eskoriatza: `16-` y `16W`). Los grupos desconocidos detienen la operación.
2. Ejecutar `scripts/optimize-images.py` con el Python que tiene Pillow. No modifica ni recorta de nuevo el logo existente.
3. Los nombres nuevos incorporan una huella del contenido para no colisionar con la numeración anterior. Se conservan las entradas previas del manifiesto y no se sobrescriben destinos existentes.
4. Una operación interrumpida conserva un diario en `assets/config/.image-import.json`. Volver a ejecutar el mismo comando verifica los destinos y reanuda. No borrar el diario para forzar la ejecución: consultar el error si un original cambió o hay una imagen corrupta.
5. Todos los WebP se verifican antes de actualizar atómicamente el manifiesto y comenzar a eliminar originales. Una interrupción durante esa limpieza se puede reanudar sin duplicar entradas.
6. Regenerar y ejecutar pruebas. Para una localidad nueva, añadir su ficha y portada a `es.local-projects.json`. No eliminar URLs publicadas sin planificar redirecciones; el checker detecta páginas antiguas que no estén en el sitemap.

Las pruebas de importación usan archivos temporales e incluyen conversión fallida, imagen corrupta, fallo de escritura del manifiesto, fallo de limpieza, original modificado, importación incremental y segunda ejecución sin cambios. No se han reconvertido las 38 fotos existentes.

Validación de este refactor: 14 regresiones pasadas con Pillow (incluidos destinos existentes y grupos desconocidos); sitio real con siete páginas y 38 fotos comprobado. Chromium: siete páginas a 390, 768 y 1440 px, sin desbordamiento ni errores de JavaScript/recursos. No se han enviado formularios. Ejecutar una sola importación de imágenes a la vez.

## Refuerzo de Eguzki Hotz — 11/11/2026

- Resaltado semántico y visual del nombre en el contenido visible de las siete páginas, con colores corporativos y sin modificar atributos, URLs, metadatos ni JSON-LD mediante el resaltador.
- Acceso a Eguzki Hotz desde el menú; título SEO de Inicio centrado en las ayudas en Euskadi. Las páginas de proyectos conservan títulos técnicos locales e incorporan una mención contextual en su descripción y enlace a las ayudas.
- Open Graph y metadatos de tarjeta social coherentes; mención semántica del programa y enlace oficial en `WebPage.mentions`, sin presentar a Foralum como organismo concedente.
- Preguntas visibles sobre gratuidad, elegibilidad y separación entre proyectos previos y próximas instalaciones. No se atribuye una concesión a los proyectos de las galerías. No se ha añadido marcado FAQ ni una página nueva.
- El énfasis visual no garantiza posiciones. Evitar repetición artificial: [políticas de Google sobre keyword stuffing](https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing) y [contenido útil](https://developers.google.com/search/docs/fundamentals/creating-helpful-content).
- Información del programa contrastada con [la ficha oficial del EVE](https://www.eve.eus/programa-de-ayudas/eguzki-hotz-programa-de-ayudas-a-la-generacion-electrica-para-autoconsumo-y-la-electrificacion-de-los-consumos-termicos-mediante-energias-renovables/). Sin nuevos porcentajes ni importes prometidos.
- 17 pruebas de regresión completas pasadas, incluidas las de imágenes y las del resaltador.
