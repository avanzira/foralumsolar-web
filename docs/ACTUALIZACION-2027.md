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

Fuentes: `assets/config/es.company.json`, `es.services.json`, `es.news.json`, `es.projects.json` (galerías industrial y pública), `image-manifest.json` y `scripts/build-site.py` (composición, localidades y proceso). No editar únicamente el HTML generado: una regeneración lo sustituye.

Los anteriores `assets/js/main.js` y `assets/css/styles.css` se conservan como código legado, pero las páginas nuevas no los cargan. Usan `site.js` y `site.css`.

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
