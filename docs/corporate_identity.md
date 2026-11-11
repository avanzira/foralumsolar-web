# Foralum Solar — Identidad corporativa

**Versión:** 1.1 · **Fecha:** 11/11/2026

**Estado:** VIGENTE · Se conserva el logo actual, sin rediseño.

**Sistema visual:** azul claro (`tema_color_azul_claro`).  
**Aplicación:** web, documentos, presentaciones, propuestas comerciales, redes y material impreso.

Este documento establece como referencia corporativa la paleta de la web actual y los logos seleccionados por la empresa. Los valores digitales proceden de `assets/css/site.css`; la marca activa está configurada en `assets/config/es.company.json`. Las reglas indicadas como **recomendación** complementan lo existente: no son especificaciones previas del diseñador original.

### Decisión confirmada — 11/11/2026

> «Me gusta más el logo actual, vamos a dejarlo como está».

- **Se mantiene la identidad ilustrada actual:** sol, panel, inversor, batería, nombre y lema, sin simplificar, redibujar, recolorear ni sustituir su lettering.
- Se conservan la tarjeta de referencia aportada y el recorte WebP ya utilizado en la cabecera. Son aplicaciones de la misma identidad, no dos direcciones de marca.
- La paleta azul claro y la tipografía de sistema de la web se mantienen. No se adopta Manrope ni IBM Plex Sans.
- Las propuestas A y B quedan como **estudios no adoptados**, únicamente en [el archivo comparativo](../drafts/brand_evolution/comparison.md). Sus SVG, fuentes y maquetas no son activos corporativos vigentes.
- Esta decisión cierra la elección del logo; **no aprueba automáticamente** el posicionamiento, las garantías o las condiciones comerciales de la [propuesta estratégica v0.2](corporate_identity_v0.2.md).

Esta revisión documenta y concreta los estilos existentes. **No modifica los archivos del logo, el CSS ni la web.**

## 1. Marca y dirección visual

| Elemento | Referencia |
|---|---|
| Nombre escrito | **Foralum Solar** |
| Nombre en el logotipo | **FORALUM SOLAR** |
| Lema del logotipo | **ENERGÍA PARA UN FUTURO MEJOR** |
| Personalidad visual | Clara, profesional, cercana y técnica. |
| Composición | Fondos blancos y azul muy claro; azul para acciones; azul oscuro para jerarquía; amarillo solar como acento. |
| Elementos del logo | Sol, panel fotovoltaico, inversor y batería, junto al nombre y al lema. |

Los degradados, sombreados y pequeños detalles verdes del logo forman parte de la ilustración. **No constituyen colores adicionales de interfaz** ni se deben extraer con cuentagotas para sustituir la paleta que sigue. Los archivos rasterizados contienen muchos tonos: su apariencia no implica una correspondencia exacta píxel a píxel con los colores planos corporativos.

## 2. Paleta corporativa principal

Valores HEX y RGB para uso digital en sRGB. Mantener los códigos exactos, sin elegir azules «parecidos» en cada soporte.

| Nombre corporativo | HEX | RGB | Variable web | Función |
|---|---|---|---|---|
| **Azul Foralum** | `#007BBD` | `0, 123, 189` | `--blue` | Color de marca principal: botones, destacados, indicadores y cifras. |
| **Azul profundo** | `#00538C` | `0, 83, 140` | `--dark` | Hover, enlaces destacados, encabezados auxiliares y franjas de confianza. |
| **Azul tinta** | `#12324C` | `18, 50, 76` | `--ink` | Texto principal, títulos y fondo del pie. |
| **Azul claro** | `#EDF7FF` | `237, 247, 255` | `--pale` | Superficies suaves, secciones alternas, bloques de apoyo y tarjetas destacadas. |
| **Amarillo solar** | `#FFCB25` | `255, 203, 37` | `--yellow` | Acentos pequeños: marcas de verificación, líneas y detalles. No usar como fondo dominante. |
| **Blanco** | `#FFFFFF` | `255, 255, 255` | Sin variable propia actualmente | Fondo general, tarjetas y texto sobre azul. `#fff` es su notación abreviada. |

### Neutros de apoyo

| Nombre | HEX | RGB | Variable web | Función |
|---|---|---|---|---|
| Gris azulado | `#526777` | `82, 103, 119` | `--muted` | Párrafos secundarios, pies de foto y notas. |
| Línea azul grisácea | `#D5E5EF` | `213, 229, 239` | `--line` | Separadores y bordes decorativos. No sustituye a un borde de control suficientemente visible. |

### Jerarquía de aplicación

1. Blanco y azul claro ocupan la mayor parte de la composición.
2. Azul tinta estructura la lectura.
3. Azul Foralum identifica la acción principal.
4. Azul profundo aporta contraste y estados interactivos.
5. Amarillo solar aparece como acento, no como un segundo color dominante.

**Recomendación:** mantener un solo botón principal por bloque y reservar los demás como enlaces o botones secundarios. No se establece un porcentaje obligatorio de cobertura de cada color.

## 3. Colores auxiliares de la web

Son valores de implementación, no nuevas familias corporativas. Reutilizarlos solo para su función o sustituirlos por los tokens principales cuando proceda, sin ampliar arbitrariamente la paleta.

| Valor | Uso actual |
|---|---|
| `#F2F9FF` | Inicio del degradado de portada. |
| `#E2F2FF` | Inicio del degradado de contacto. |
| `#F6FBFF` | Final del degradado de contacto. |
| `#EEF6FF` | Texto principal sobre el fondo oscuro del pie. |
| `#C4D4E0` | Texto secundario de copyright en el pie. |
| `#99B1C2` | Bordes de campos de formulario. |
| `#A96D00` | Contorno de foco visible del teclado. Es un color funcional, no el amarillo de marca. |
| `#FFFFFFED` | Blanco con alfa `237/255` (aprox. 93 %) en la cabecera. |
| `#FFFFFF25` | Blanco con alfa `37/255` (aprox. 15 %) en separadores del pie. |
| `#12324C20` | Azul tinta con alfa `32/255` (aprox. 13 %) en sombras. |
| `#06192CE6` | Fondo del visor de fotos con alfa `230/255` (aprox. 90 %). |

En los códigos de ocho dígitos se usa **`#RRGGBBAA`**: los dos últimos dígitos son opacidad, no un cambio del color base.

### Degradados actuales

```css
/* Portada */
background: linear-gradient(120deg, #f2f9ff, #fff 70%);

/* Contacto */
background: linear-gradient(120deg, #e2f2ff, #f6fbff);
```

No aplicar estos degradados al archivo del logotipo ni crear versiones nuevas de marca recoloreándolo.

## 4. Combinaciones y legibilidad

Contrastes calculados sobre colores planos mediante luminancia relativa sRGB, redondeados a dos decimales. Son mediciones de combinaciones concretas, **no una certificación de accesibilidad de la web**. Transparencias, fotografías, tamaño y peso tipográfico requieren una comprobación específica en la pieza final.

| Texto / fondo | Relación de contraste | Uso recomendado |
|---|---|---|
| Azul tinta / blanco | `13,24:1` | Texto y títulos. |
| Gris azulado / blanco | `5,89:1` | Texto secundario. |
| Blanco / Azul Foralum | `4,60:1` | Botón principal actual. Evitar aclarar el azul o reducir la opacidad. |
| Blanco / azul profundo | `8,03:1` | Franjas y botones oscuros. |
| Azul tinta / azul claro | `12,20:1` | Secciones claras y tarjetas. |
| Gris azulado / azul claro | `5,43:1` | Texto secundario en superficies suaves. |
| Amarillo solar / azul profundo | `5,28:1` | Acentos y verificaciones sobre franja oscura. |
| Amarillo solar / blanco | `1,52:1` | Solo decoración; evitar texto o información que dependa de esta combinación. |

Reglas de uso:

- No usar el amarillo como texto sobre blanco o azul muy claro.
- No sustituir texto por color: estados e información importante deben tener etiquetas o símbolos comprensibles.
- Mantener foco de teclado visible; no eliminar contornos por motivos estéticos.
- El foco actual `#A96D00` sobre blanco tiene contraste `4,31:1`. Es un contorno de interfaz; no asumir por ello que ese color es adecuado para todo texto pequeño.
- En fotografías, colocar el texto sobre una superficie suficientemente uniforme y contrastada, no directamente sobre detalles del panel o del paisaje.

## 5. Logos y archivos oficiales de trabajo

Las rutas de esta tabla son relativas a la raíz del repositorio. Las dimensiones y modos se han comprobado en los archivos existentes.

| Archivo | Formato / dimensiones | Estado y uso |
|---|---|---|
| `assets/img/brand/foralum-azul.webp` | WebP RGB · **1000 × 296 px** | **Logo activo para web.** Recorte de la parte de marca del original seleccionado, sin la franja de contactos. Fondo claro incrustado; no es transparente. |
| `assets/img/fliers/logo_tema_color_azul_claro.png` | PNG RGB · **1774 × 887 px** | **Original raster de referencia seleccionado.** Incluye marca, teléfono, WhatsApp, email y web. Usar completo como tarjeta de contacto, no como logo compacto de navegación. No es transparente. |
| `assets/img/fliers/flier_tema_color_azul_claro.png` | PNG RGB · **1024 × 1536 px** | **Referencia visual del tema.** Material promocional, no un archivo de logo. Sus mensajes comerciales no quedan automáticamente aprobados por aparecer en él. |
| `assets/img/brand/foralumSolar.png` | PNG RGBA · **360 × 213 px** | Histórico. No utilizar en nuevas piezas del sistema azul claro. |
| `assets/img/brand/foralumSolar.webp` | WebP RGBA · **300 × 300 px** | Histórico. No utilizar en nuevas piezas del sistema azul claro. |

Los demás archivos que puedan existir en `assets/img/fliers/`, con nombres de exportación o hash, son material aportado, no variantes oficiales del logo por el mero hecho de estar en esa carpeta. Tampoco lo son los recursos de `drafts/brand_evolution/`.

### Vista del logo activo

![Foralum Solar. Energía para un futuro mejor](../assets/img/brand/foralum-azul.webp)

[Original de referencia con datos de contacto](../assets/img/fliers/logo_tema_color_azul_claro.png) · [Flier de referencia](../assets/img/fliers/flier_tema_color_azul_claro.png)

### Selección por soporte

- **Web:** `foralum-azul.webp`, manteniendo su proporción.
- **Tarjeta de contacto:** `logo_tema_color_azul_claro.png` completo, con proporción **2:1**. No incrustarlo en una cabecera pequeña: el teléfono, el correo y la web deben seguir siendo legibles. Comprobar sus datos antes de reutilizarlo.
- **Documentos y presentaciones:** usar el logo activo si la aplicación admite WebP; si necesita PNG, exportar una copia desde la referencia sin reconstruir letras ni ilustraciones. No reutilizar la tarjeta completa cuando solo se necesita la marca.
- **Impresión pequeña:** trabajar desde el original de mayor resolución y comprobar la calidad al tamaño final con la imprenta. La resolución en píxeles no garantiza calidad para cualquier tamaño físico.
- **Gran formato:** solicitar un original vectorial auténtico o una adaptación aprobada. No ampliar indefinidamente el WebP de cabecera.
- **Avatar, favicon y espacio cuadrado:** no hay un isotipo independiente aprobado en el repositorio. El favicon actual utiliza el mismo WebP horizontal. Los símbolos A/B no se adoptan como atajo; cualquier adaptación específica requerirá un encargo y una aprobación expresos.

## 6. Reglas de uso del logo

### Mantener

- La proporción original: el logo activo tiene relación aproximada **3,38:1**.
- Composición, lettering, lema, ilustración y colores del archivo seleccionado.
- Fondo blanco o muy claro compatible con su fondo incrustado.
- Espacio libre alrededor y separación respecto a botones, textos y bordes.

### Evitar

- Estirar, comprimir, inclinar, girar o alterar la relación de aspecto.
- Cambiar los colores de la palabra SOLAR, el sol o los equipos para adaptarlos a otra pieza.
- Sustituir la tipografía del lettering por una fuente que «se parezca».
- Eliminar el lema o separar los componentes sin una variante expresamente aprobada.
- Añadir sombras, contornos, filtros o degradados encima del logo.
- Presentar el rectángulo claro incrustado sobre un fondo oscuro como si fuera una versión negativa.
- Usar los archivos históricos o las propuestas A/B en paralelo con el logo vigente en una misma campaña.

### Área de protección y tamaño

**Recomendación de maquetación, no geometría oficial del diseñador:** reservar alrededor un margen mínimo de **un cuarto de la altura del logo**. Ejemplo: a 80 px de alto, dejar unos 20 px libres por lado fuera del archivo. Su margen interno no sustituye automáticamente esa separación.

La web muestra actualmente el logo a **255 px de ancho** en escritorio amplio y **210 px** en tamaños inferiores. Son tamaños de aplicación, no mínimos universales de marca. Si el lema no se lee al tamaño de salida, aumentar el tamaño o solicitar una versión compacta aprobada; no borrar detalles por cuenta propia.

Ejemplo de inserción sin deformación:

```html
<img
  src="/assets/img/brand/foralum-azul.webp"
  width="1000"
  height="296"
  alt="Foralum Solar. Energía para un futuro mejor"
  style="width:255px;max-width:100%;height:auto"
/>
```

No se dispone de un maestro vectorial auténtico del **logo actual** ni de versiones negativa, monocroma o transparente aprobadas de esa identidad. Los SVG de los estudios A/B son dibujos alternativos no adoptados, no maestros del logo vigente. No etiquetar una conversión automática o vectorización como «original».

## 7. Tipografía

### Interfaz y textos digitales

Familia actual, sin descarga de fuentes externas:

```css
font-family: system-ui, -apple-system, 'Segoe UI', sans-serif;
```

La fuente concreta depende del sistema operativo. **No es una familia comercial única que garantice la misma apariencia en todos los equipos.**

| Aplicación | Tratamiento actual |
|---|---|
| Texto general | Interlineado `1.65`, color azul tinta. |
| H1 principal | Peso `800`; tamaño fluido `clamp(2.5rem, 4.2vw, 4.3rem)`; interlineado `1.12`. En móvil estrecho, la portada aplica `2.55rem`. |
| H1 de proyectos | Tamaño fluido `clamp(2.5rem, 5vw, 4.5rem)`; conserva el peso e interlineado del H1. |
| H2 | Tamaño fluido `clamp(2rem, 3.2vw, 3rem)`; interlineado `1.12`. |
| H3 general | Tamaño `1.3rem`; interlineado `1.12`. Algunos componentes tienen ajustes locales. |
| Títulos H1/H2/H3 | Espaciado de letras `-0.035em`. |
| Entradilla (`.lead`) | Tamaño `1.15rem`, interlineado `1.65`, gris azulado. |
| Antetítulos | Mayúsculas, peso `800`, tamaño habitual `.75rem`, espaciado `.13em`, azul profundo. |
| Botones | Peso `750`, tamaño `.9rem`. El renderizado puede aproximar pesos si la fuente del sistema no los ofrece. |
| Nota secundaria (`.muted`) | Tamaño `.84rem`, gris azulado; no reducir contraste mediante opacidad arbitraria. |

**Recomendación para documentos:** Segoe UI si está disponible, con una sans serif legible de sustitución si no lo está. Comprobar saltos de línea y exportación a PDF. La tipografía original del logotipo y la manuscrita del flier no están identificadas: no atribuirles un nombre sin el archivo fuente o confirmación del diseñador.

**Fuentes de las propuestas:** Manrope e IBM Plex Sans permanecen exclusivamente en el estudio A/B, con sus licencias. No son tipografías corporativas aprobadas ni se cargan en la web. Mantener el lettering como imagen; no reconstruirlo con la fuente de los textos.

## 8. Componentes y estilo gráfico

- **Botón principal:** Azul Foralum, texto blanco, radio de 9 px, relleno actual `14px 22px`; hover azul profundo.
- **Botón secundario:** blanco, texto azul profundo y borde azul grisáceo; hover oscuro con texto blanco.
- **Tarjetas:** fondo blanco, borde `#D5E5EF`, radio base **18 px**, sombras discretas cuando aporten jerarquía.
- **Espaciado:** composición aireada, bloques claramente separados y alineaciones constantes. No llenar toda la superficie con mensajes.
- **Separadores:** finos y suaves; no usar amarillo como línea de lectura esencial sobre blanco.
- **Iconografía:** simple, consistente y reconocible. No mezclar varios estilos de iconos en una misma pieza.
- **Fotografía destacada:** imagen real de una instalación; los recortes asimétricos de la web son un recurso de maquetación, no una modificación de la foto original.
- **Movimiento:** sutil y prescindible; respetar la preferencia de reducción de movimiento del usuario.

### Medidas vigentes de interfaz

Estas medidas describen `assets/css/site.css`, no una escala nueva ni reglas universales para impresión.

| Elemento | Estilo actual |
|---|---|
| Contenedor | Ancho `min(1200px, calc(100% - 64px))`, centrado; hasta `900px` de viewport, `calc(100% - 40px)`. |
| Cabecera | Fija al desplazarse (`sticky`), fondo `#FFFFFFED`, borde inferior de 1 px y desenfoque de 12 px. Bloque interior con altura mínima de 100 px; hasta `900px`, 82 px y posibilidad de varias filas. |
| Logo en cabecera | Ancho 255 px; hasta `1050px`, 210 px. Altura automática, sin filtros ni cambios de archivo. |
| Sección general | Relleno vertical 90 px; hasta `900px`, 60 px; hasta `560px`, 50 px. Portada y otros bloques tienen medidas específicas. |
| Retículas de servicios y proyectos | 3 columnas; hasta `900px`, 2; hasta `560px`, 1. Separación de 24 px. |
| Tarjeta de servicio | Borde de 1 px `--line`, radio `--radius` (18 px), relleno de 30 px; hasta `560px`, 25 px. |
| Tarjeta de proyecto | Radio de 18 px, borde de 1 px; foto de 220 px de alto con `object-fit: cover`; cuerpo con relleno de 26 px. |
| Galería | 3 columnas; hasta `900px`, 2. Separación de 18 px, reducida a 10 px hasta `560px`; fotos de 290 px de alto, reducidas a 190 px en ese último tramo. No pasa a una sola columna en móvil. |
| Campos de formulario | Fondo blanco, texto azul tinta, borde de 1 px `#99B1C2`, radio de 6 px, relleno `10px 12px`. |
| Foco de teclado | `outline: 3px solid #A96D00`, separado 5 px del elemento. No sustituirlo por el amarillo decorativo. |
| Sombra de la etiqueta sobre foto | `0 15px 45px #12324C20`; no aplicarla automáticamente a todas las tarjetas. |
| Movimiento reducido | Desplazamiento no animado y transiciones desactivadas con `prefers-reduced-motion: reduce`. |

### Aplicación fuera de la web

Como **recomendación de maquetación**: fondo blanco o azul claro, texto azul tinta, títulos claros, una acción principal azul y acentos amarillos puntuales. Reutilizar el logo vigente sobre una superficie clara y comprobar la lectura al tamaño final. No copiar medidas CSS en píxeles como si fueran medidas de imprenta ni adoptar las plantillas A/B; las piezas nuevas deben revisarse por separado.

Los iconos de WhatsApp o de fabricantes pertenecen a sus identidades respectivas. Sus colores no se incorporan por ello a la paleta Foralum. No presentar marcas de equipos como una certificación, asociación o garantía no confirmada.

### Resaltado de la campaña Eguzki Hotz

El nombre del programa se destaca en el texto visible mediante `<strong class="aid-highlight">`, utilizando azul profundo, fondo azul claro y un subrayado decorativo amarillo. En el H1 se mantiene el Azul Foralum, sin fondo adicional. No se incorporan colores nuevos ni se altera el logotipo.

Este tratamiento es una regla de campaña, no una nueva marca corporativa: no aplicar el resaltado dentro de URLs, metadatos, atributos de imágenes o datos estructurados, ni insertar el nombre en textos sin relación con la ayuda.

## 9. Fotografía y material comercial

- Priorizar fotografías propias de instalaciones, paneles, baterías, cuadros y acabados reales.
- No presentar imágenes ilustrativas del flier como fotografías de proyectos ejecutados.
- Mantener colores naturales; evitar filtros intensos o recoloraciones azules artificiales.
- Corregir orientación, optimizar para el soporte y no deformar.
- En web, usar los WebP optimizados y el manifiesto existente; seguir `scripts/optimize-images.py` para importaciones nuevas.
- No publicar datos personales, domicilios precisos, documentación o identificadores sensibles que puedan aparecer en una fotografía sin revisarlos antes.
- Utilizar textos alternativos que describan la imagen; no repetir listas de palabras clave.

La identidad visual es duradera. Una ayuda, un precio, una capacidad, una fecha como 2027 o una condición comercial son **contenido de campaña**, no parte permanente del logo ni de la paleta. Validar esos datos por separado antes de reutilizar un flier antiguo. Climatización sigue fuera del alcance comercial aprobado de la web aunque aparezca en el flier de referencia.

## 10. Impresión y necesidades técnicas futuras

La referencia disponible es **digital RGB**. No hay equivalencias CMYK, Pantone, RAL ni perfiles de impresión aprobados en el repositorio.

- No inventar un Pantone ni presentar una conversión matemática RGB→CMYK como equivalencia oficial.
- Acordar con la imprenta soporte, perfil de color, tintas y pruebas; aprobar una muestra antes de tiradas relevantes.
- Conservar los archivos fuente RGB y entregar las adaptaciones de imprenta claramente identificadas por soporte y versión.

No hay un rediseño pendiente de ejecución. Las siguientes son necesidades técnicas **solo si un soporte las requiere**; no autorizan a cambiar el logo actual ni a generar variantes automáticamente:

- [ ] Obtener el maestro vectorial auténtico del logo actual, si existe; cualquier reconstrucción necesitaría aprobación específica y comparación con la referencia.
- [ ] Valorar una adaptación para formatos pequeños únicamente si se encarga; no reutilizar los símbolos de A/B.
- [ ] Valorar transparencia, negativo o una tinta únicamente si el soporte lo exige, preservando la identidad y con aprobación previa.
- [ ] Área de protección y tamaños mínimos definitivos por soporte.
- [ ] Equivalencias de impresión y prueba de color aprobadas.
- [ ] Identificación de tipografías originales del material gráfico, si se quiere reproducirlo fuera del archivo raster.

## 11. Tokens para desarrolladores

Copiar los valores existentes, manteniendo los mismos nombres en el proyecto:

```css
:root {
  --ink: #12324c;
  --muted: #526777;
  --blue: #007bbd;
  --dark: #00538c;
  --pale: #edf7ff;
  --line: #d5e5ef;
  --yellow: #ffcb25;
  --radius: 18px;
}
```

El blanco y los auxiliares actualmente no tienen variables propias en la hoja de estilos. No presentar nombres de tokens nuevos como si ya estuvieran implementados. Esta documentación **no modifica CSS, imágenes ni plantillas**.

### Mantenimiento

1. Este documento es la referencia de uso corporativo; `site.css` y la configuración de marca describen su implementación actual en la web.
2. Ante una discrepancia, revisarla y aprobar el cambio antes de copiar colores de otro archivo o restaurar una variante histórica.
3. Si se cambia la identidad, actualizar conjuntamente documento, tokens, configuración, activos y ejemplos; registrar fecha y versión.
4. Mantener los originales aportados separados de sus derivados optimizados. No sobrescribir el único maestro disponible para obtener una variante.
5. No incluir datos de contacto en el logo de navegación: mantenerlos como texto/enlaces actualizables, usando la configuración de la empresa.
6. El estudio A/B se conserva como histórico no adoptado. No convertir sus fuentes, símbolos o maquetas en recursos vigentes sin una decisión nueva y expresa.

### Registro de versiones

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 11/11/2026 | Inventario inicial de colores, activos y reglas de la identidad azul claro. |
| 1.1 | 11/11/2026 | Decisión de conservar el logo actual; estudios A/B no adoptados; tipografía vigente y estilos de componentes, maquetación y adaptación documentados. Sin cambios en web ni imágenes. |

### Lista de comprobación de una pieza nueva

- [ ] Logo vigente, con proporciones y espacio libre correctos.
- [ ] Colores exactos de esta paleta; sin azules aproximados ni nuevas variantes no aprobadas.
- [ ] Contraste y legibilidad comprobados al tamaño final.
- [ ] Jerarquía clara, tipografía consistente y pocas acciones principales.
- [ ] Fotos propias o material con derechos de uso, sin confundir ilustraciones con casos reales.
- [ ] Condiciones comerciales y datos de contacto vigentes comprobados por separado.
- [ ] Formato, resolución y perfil adecuados al soporte.
- [ ] Sin afirmaciones de certificación o garantías deducidas del diseño o de los logos de fabricantes.
