# Foralum Solar — Comparación de dos propuestas de identidad

**11/11/2026 · Fase de diseño · BORRADORES NO APROBADOS**

Este estudio ejecuta el encargo de `docs/revision corporate identity.md`. Hay **exactamente dos direcciones**, A y B, y cinco variantes de logo en cada una. No se modifican originales, manual, web, CSS ni configuración de marca. Los archivos se conservan exclusivamente en `drafts/brand_evolution/`.

## Abrir primero

- [Visor comparativo local](index.html): ambas láminas y referencia original. Se puede abrir directamente con el navegador; no depende de servicios externos.
- **A:** [presentación PNG](proposal_A/presentation.png) · [presentación SVG](proposal_A/presentation.svg) · [sistema de logos](proposal_A/logos.svg).
- **B:** [presentación PNG](proposal_B/presentation.png) · [presentación SVG](proposal_B/presentation.svg) · [sistema de logos](proposal_B/logos.svg).

Las láminas PNG miden **1600 × 3200 px**. Están pensadas para comparar ampliando a tamaño real, no solo como miniaturas. Los SVG conservan geometría y texto editables, con la fuente embebida para la visualización en navegador.

## 1. Referencias estudiadas

- Manual vigente `docs/corporate_identity.md`: paleta, logo raster actual y reglas de uso.
- Documento de trabajo `docs/corporate_identity_v0.2.md`: evolución sin ruptura, arquitectura y límites de las promesas.
- Ficha `docs/corporate_identity_v0.2_ficha.md`: público, tres mensajes y alcance del acompañamiento.
- Logo activo, tarjeta de marca y flier azul claro: inspección visual directa, sin editarlos ni reconstruir su lettering.

El posicionamiento es común a las dos propuestas:

> Fotovoltaica y almacenamiento en Euskadi, con una instalación cuidada y acompañamiento de principio a fin.

> Diseñamos tu instalación según tu consumo y tus necesidades de almacenamiento y respaldo. Optimizamos las subvenciones disponibles para tu proyecto.

> Más autonomía energética para tu hogar. Nosotros nos ocupamos de la burocracia para que disfrutes de tranquilidad durante todo el proceso.

Estos mensajes se aplican fuera del logotipo. El lema provisional se conserva únicamente en composiciones con espacio suficiente: «Energía para un futuro mejor».

## 2. Propuesta A — Continuidad solar

### Concepto

Simplificar el universo ilustrado existente para conservar el reconocimiento: sol con rayos, panel inclinado, referencias esquemáticas a inversor y almacenamiento, y nombre apilado. Pasar del volumen y la textura a un dibujo plano y consistente.

### Qué conserva

- La asociación inmediata de sol + panel + equipos.
- FORALUM sobre SOLAR, con SOLAR en azul y FORALUM en azul tinta.
- El amarillo del sol y la inclinación del panel.
- La relación visual con el material que ya pueden conocer los clientes.

### Qué cambia y por qué

- Se eliminan degradados, marcas de equipos, efectos de volumen y detalles pequeños que no aportan reconocimiento.
- Inversor y batería se tratan como siluetas, no como productos o modelos concretos.
- Nueva composición tipográfica Manrope, exclusiva de esta propuesta. **No se ha modificado el lettering del original.**
- Las formas son vectoriales; las separaciones del panel son huecos, no líneas blancas incrustadas en un fondo.

### Tipografía: Manrope

Manrope propone un tono geométrico, limpio y cercano, con peso suficiente para el nombre apilado. Su tratamiento es más amable que industrial y acompaña bien la continuidad de una marca residencial.

Usos comparados: 800 para el wordmark de A; 600 para titulares y jerarquías; 400 para texto y tablas. El espécimen incluye tildes, ñ, ü, localidades y cifras/unidades. Se ha comprobado la cobertura de los caracteres de muestra en el archivo suministrado.

**Ventajas:** reconocimiento de la identidad previa; actividad fácil de entender; presencia comercial cercana; versión ilustrada alineada con la marca habitual.

**Inconvenientes:** más elementos en el símbolo; a 32 px las referencias a equipos dejan de ser claramente descriptivas; el nombre apilado ocupa más altura; el lema no debe acompañar reducciones pequeñas.

**Cuándo elegirla:** si la prioridad es que un cliente actual identifique el cambio como una limpieza del logo que ya conoce.

## 3. Propuesta B — Geometría energética

### Concepto

Un sol naciente reducido a un arco y un panel de cuatro células inclinadas. Nombre en una sola línea. El conjunto es intencionadamente más sintético, técnico y adaptable a nuevos soportes.

### Qué conserva

- El reconocimiento solar mediante amarillo + azul.
- El panel y su inclinación como vínculo con la identidad existente.
- La jerarquía de FORALUM en azul tinta y SOLAR en azul.
- Nombre y lema, sin añadir submarcas ni campañas al logo.

### Qué cambia y por qué

- Se retiran las representaciones de inversor y batería del símbolo para no condicionar la marca a un catálogo de equipos.
- Se pasa de una escena ilustrada a una geometría de pocos elementos.
- Wordmark horizontal de una línea: más adecuado para cabeceras y piezas de poca altura.
- El símbolo funciona sin el nombre y con pocos detalles; la versión negativa y la monocroma conservan su estructura.

### Tipografía: IBM Plex Sans

IBM Plex Sans plantea una voz más técnica y editorial. Su dibujo aporta contraste frente a la dirección A sin recurrir a otra paleta ni a una estética excesivamente fría.

Usos comparados: 600 para wordmark y titulares; 400/500 para texto, cifras y tablas. Se utiliza anchura normal, no una deformación horizontal. Se ha comprobado la cobertura de los caracteres de muestra en el archivo suministrado.

**Ventajas:** lectura clara en pequeño; menos elementos que reproducir; adaptación sencilla a avatar y una tinta; arquitectura menos dependiente de los equipos instalados.

**Inconvenientes:** mayor distancia respecto al logo ilustrado; el sol/panel es un territorio habitual del sector y la distintividad debe seguir trabajándose; necesita repetición consistente para construir reconocimiento propio.

**Cuándo elegirla:** si la prioridad es profesionalizar el uso cotidiano digital y documental, aceptando un paso de simplificación más visible.

## 4. Licencias y archivos tipográficos

Las dos fuentes se incluyen **sin modificar y sin instalar en el sistema**, dentro de `fonts/`. Se incrustan en los SVG mediante `@font-face`; no hay solicitudes a Google Fonts al abrir las propuestas.

| Propuesta | Familia y archivo local | Pesos utilizados | Licencia incluida |
|---|---|---|---|
| A | Manrope · `fonts/Manrope-variable.ttf` | 400, 500, 600 y 800 | [Manrope-OFL.txt](fonts/Manrope-OFL.txt) |
| B | IBM Plex Sans · `fonts/IBMPlexSans-variable.ttf` | 400, 500 y 600 | [IBMPlexSans-OFL.txt](fonts/IBMPlexSans-OFL.txt) |

Ambas licencias son **SIL Open Font License 1.1**: permiten uso y embebido en proyectos comerciales, documentos y aplicaciones, respetando sus condiciones. Se mantienen los avisos de autoría y licencia; no se venden los archivos de fuente por separado. En Plex se conserva el aviso de nombre reservado. No se han renombrado ni modificado las fuentes.

Fuentes primarias consultadas y descargadas el 11/11/2026:

- [Manrope — repositorio Google Fonts](https://github.com/google/fonts/tree/main/ofl/manrope) y [licencia original](https://raw.githubusercontent.com/google/fonts/main/ofl/manrope/OFL.txt).
- [IBM Plex Sans — repositorio Google Fonts](https://github.com/google/fonts/tree/main/ofl/ibmplexsans) y [licencia original](https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsans/OFL.txt).

La licencia de la fuente no supone una autorización de marca de sus autores ni certifica la originalidad o registrabilidad del símbolo propuesto. No se ha realizado una búsqueda de marcas similares.

**Edición:** los textos siguen siendo texto, no contornos. Algunos editores no interpretan fuentes embebidas o variables igual que un navegador. Para revisarlas sin instalar nada, utilizar las vistas PNG o el visor; para una futura edición profesional, el diseñador debe cargar la fuente suministrada o generar contornos en una copia de exportación después de aprobar la dirección. No tratar estos SVG como artes finales universales.

## 5. Comparación sobre los mismos escenarios

| Elemento | Dimensiones y contenido comunes |
|---|---|
| Lámina principal | 1600 × 3200 px: cinco variantes, familia, muestras de lectura, web, A4 y formatos compactos. |
| Sistema de logos | Lámina SVG/PNG de 1440 × 1050 px. |
| Cabecera web | SVG/PNG de 1440 × 570 px, con mismo menú, mensaje principal, argumento técnico, contacto y esquema. No es una modificación ni una nueva versión de la web real. |
| Presupuesto | SVG A4 de 210 × 297 mm, viewBox 840 × 1188; PNG de 840 × 1188 px para evaluación, no un arte final de imprenta. Mismo cliente ficticio, conceptos, cantidades e importes. |
| Avatar / perfil | SVG y PNG de 512 × 512 px; símbolo propio, no imitación del logo de WhatsApp. |
| Favicon | SVG/PNG de **32 × 32 px**, mostrado a escala real y ampliado ×3 en la lámina. |

Los datos del cliente no corresponden a una persona real. Los importes —5.600,00 €, 2.800,00 €, 11.000,00 € y 3.600,00 €; suma 23.000,00 €— son **inventados para diseño**, no estimaciones, tarifas ni oferta. No se calcula ni presupone el tratamiento fiscal aplicable.

No se presentan garantías como promesas comerciales verificadas. La geometría de casa/batería/sol de la cabecera es una ilustración de apoyo idéntica en A y B, no un esquema de conexión ni una prueba de prestaciones.

## 6. Legibilidad y versatilidad observadas

Valoración de estos bocetos, no resultado de un estudio con clientes ni de ensayos de producción:

| Criterio | A | B |
|---|---|---|
| Continuidad con el logo ilustrado | Mayor: conserva escena y nombre apilado. | Menor: conserva color y origen solar, pero cambia la arquitectura. |
| Lectura de la actividad | Más explícita por los equipos. | Más abstracta; el descriptor comercial aporta contexto. |
| Favicon a 32 px | Reconocible como solar; equipos y detalles pierden precisión. | El arco y las cuatro células mantienen una estructura clara. |
| Cabecera de poca altura | El apilado necesita reservar altura. | Una línea de nombre aprovecha mejor el ancho. |
| Una tinta / negativo | Viable, pero con más separaciones y piezas. | Menos formas y espacios más amplios. |
| Evolución hacia otras soluciones energéticas | Más vinculada a equipos concretos. | Menos dependiente del catálogo. |
| Reproducción física | Requiere prueba de bordado/vinilo y ajuste de detalles. | La síntesis ofrece mejor punto de partida; sigue necesitando prueba real. |

Se mantiene exactamente la paleta del manual. No se atribuye al nuevo dibujo una mejora automática de accesibilidad, conversión o SEO. Los logotipos no sustituyen el contenido textual de la empresa.

## 7. Recomendación del estudio

**Recomiendo B como dirección para desarrollar**, si buscamos una identidad cotidiana más compacta, técnica y adaptable a cabeceras, documentos y perfiles. La reducción a arco + cuatro células hace que el símbolo se lea mejor en la prueba de 32 px y evita representar un equipo distinto por cada servicio futuro.

**Elegiría A si la continuidad de reconocimiento inmediato pesa más que la reducción gráfica.** Es una evolución comprensible del material actual y permite una transición menos abrupta.

En ambos casos conservaría la ilustración original como recurso comercial, sin presentarla como un tercer logo nuevo. No propongo mezclar el símbolo B con el wordmark A como una tercera dirección sin una nueva revisión.

La recomendación es orientativa: **ninguna propuesta queda aprobada**. Antes de arte final hay que resolver proporciones ópticas, tamaño mínimo, espacio de protección, lema y pruebas sobre soportes reales. No se han fijado equivalencias de imprenta ni se ha comprobado bordado, vinilo o registro de marca.

## 8. Inventario de entregables

En cada carpeta `proposal_A/` y `proposal_B/`:

- `presentation.svg` / `presentation.png`: lámina completa.
- `logos.svg` / `logos.png`: cinco variantes juntas.
- `horizontal.svg` / `.png`: principal con lema y fondo transparente.
- `compact.svg` / `.png`: sin lema y fondo transparente.
- `isotype.svg` / `.png`: símbolo cuadrado y transparente.
- `monochrome.svg` / `.png`: una tinta azul tinta, transparente.
- `negative.svg` / `.png`: una tinta blanca, transparente; visualizar sobre fondo oscuro. La lámina muestra su aplicación sobre azul tinta.
- `avatar.svg` / `.png`, `profile.svg` / `.png`: iconos de perfil con superficie azul claro.
- `favicon.svg` / `.png`: variante de 32 × 32 px.
- `web-header.svg` / `.png`: escenario comparativo web.
- `budget-a4.svg` / `.png`: presupuesto A4 ilustrativo.

Además:

- `index.html`: visor local, con referencia original incrustada sin alterarla.
- `generate.py`: fuente del dibujo vectorial y las aplicaciones; requiere Pillow para métricas, ya disponible en el entorno temporal de trabajo. No instala nada ni escribe fuera de esta carpeta.
- `validate.py` / `validation.json`: comprobaciones reproducibles y resultado final.
- `source-integrity.json`: huellas de los archivos originales para verificar que siguen intactos.
- `fonts/`: dos fuentes variables originales y sus licencias.
- `provenance.json`: procedencia y huellas de los binarios tipográficos incluidos.

## 9. Cómo revisar y qué decidir después

1. Abrir las dos presentaciones a la misma escala.
2. Comparar primero el nombre y el símbolo; después cabecera, presupuesto y favicon real.
3. Valorar reconocimiento de marca frente a síntesis y facilidad de uso.
4. Elegir A o B, o dar correcciones concretas sobre una de ellas.
5. Solo con permiso posterior, desarrollar el sistema final y planificar la implantación. **No publicar ni sustituir logos al elegir una preferencia.**

Reproducción local opcional: ejecutar `generate.py` con un Python que ya tenga Pillow. Los PNG requieren renderizar los SVG con las fuentes cargadas; el SVG A4 debe rasterizarse usando su viewBox a 840 × 1188 para reproducir la vista adjunta. Los PNG existentes permiten revisar todo sin instalar dependencias.
