#!/usr/bin/env python3
"""Generate exactly two editable vector design studies, isolated from the live website.
Requires Pillow only for font metrics. PNG previews are rendered from SVG in Chromium.
"""
from __future__ import annotations

import base64
from dataclasses import dataclass
from html import escape
from pathlib import Path
import hashlib
import json
from PIL import ImageFont

ROOT = Path(__file__).resolve().parent
INK, BLUE, DARK, PALE, YELLOW, WHITE = '#12324C', '#007BBD', '#00538C', '#EDF7FF', '#FFCB25', '#FFFFFF'
MUTED, LINE = '#526777', '#D5E5EF'
MAIN = 'Fotovoltaica y almacenamiento en Euskadi, con una instalación cuidada y acompañamiento de principio a fin.'
TECH = 'Diseñamos tu instalación según tu consumo y tus necesidades de almacenamiento y respaldo. Optimizamos las subvenciones disponibles para tu proyecto.'
BENEFIT = 'Más autonomía energética para tu hogar. Nosotros nos ocupamos de la burocracia para que disfrutes de tranquilidad durante todo el proceso.'
LEMA = 'ENERGÍA PARA UN FUTURO MEJOR'


@dataclass(frozen=True)
class Study:
    key: str
    family: str
    file: str
    concept: str
    subtitle: str
    maximum_weight: int


STUDIES = [
    Study('A', 'Manrope', 'Manrope-variable.ttf', 'Continuidad solar', 'Reconocimiento, cercanía y oficio.', 800),
    Study('B', 'IBM Plex Sans', 'IBMPlexSans-variable.ttf', 'Geometría energética', 'Precisión, síntesis y versatilidad.', 700),
]


def rect(x: float, y: float, w: float, h: float, fill: str = WHITE, radius: float = 0, stroke: str | None = None) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}"'+(f' stroke="{stroke}"' if stroke else '')+'/>'


def text(x: float, y: float, value: str, size: float = 22, weight: int = 400, fill: str = INK, spacing: float = 0, anchor: str = 'start') -> str:
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" letter-spacing="{spacing}" text-anchor="{anchor}">{escape(value)}</text>'


def font(study: Study, size: float, weight: int = 400) -> ImageFont.FreeTypeFont:
    result = ImageFont.truetype(str(ROOT / 'fonts' / study.file), round(size))
    axes = result.get_variation_axes()
    result.set_variation_by_axes([min(study.maximum_weight, weight)] + [axis['default'] for axis in axes[1:]])
    return result


def paragraph(study: Study, x: float, y: float, value: str, width: float, size: float = 22, weight: int = 400, fill: str = INK, leading: float | None = None) -> str:
    metric = font(study, size, weight)
    lines, line = [], ''
    for word in value.split():
        candidate = f'{line} {word}'.strip()
        if line and metric.getlength(candidate) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    step = leading or size * 1.45
    return ''.join(text(x, y + i * step, item, size, weight, fill) for i, item in enumerate(lines))


def symbol(study: Study, mode: str = 'color') -> str:
    """Both symbols use a 140-square design grid. Empty spaces remain transparent."""
    mono = mode in {'mono', 'negative'}
    ink = WHITE if mode == 'negative' else INK
    blue = ink if mono else BLUE
    dark = ink if mono else DARK
    sun = ink if mono else YELLOW
    output = []
    if study.key == 'A':
        # Preserve the illustrated identity's sun, tilted panel, inverter and storage silhouettes.
        output.append(f'<circle cx="45" cy="44" r="23" fill="{sun}"/>')
        for angle in range(0, 360, 45):
            output.append(f'<path d="M40 12 L45 0 L50 12 Z" fill="{sun}" transform="rotate({angle} 45 44)"/>')
        output.append(f'<path d="M91 31 H106 Q110 31 110 35 V88 H84 V38 Q84 34 91 31Z" fill="{dark}"/>')
        # Small counters are actual negative spaces instead of extra colors.
        output.append(f'<path d="M88 38 H106 V59 H88Z M88 64 H106 V84 H88Z" fill="{WHITE if not mono else ink}" opacity="{0.22 if not mono else 1}"/>')
        output.append(f'<rect x="116" y="58" width="14" height="5" rx="1" fill="{dark}"/>')
        for row in range(3):
            yy = 65 + row * 17
            output.append(f'<rect x="112" y="{yy}" width="24" height="14" rx="2" fill="{dark}"/>')
            if not mono:
                output.append(f'<rect x="116" y="{yy+5}" width="8" height="3" rx="1" fill="{sun}"/>')
        # 3 x 3 panel: independent parallelogram cells, no white-filled separator lines.
        def point(u: float, v: float) -> tuple[float, float]:
            return 25 + 67*u - 23*v, 60 - 7*u + 66*v
        for row in range(3):
            for col in range(3):
                u0, u1 = col/3+.012, (col+1)/3-.012
                v0, v1 = row/3+.012, (row+1)/3-.012
                coords = [point(u0,v0),point(u1,v0),point(u1,v1),point(u0,v1)]
                output.append('<polygon points="'+' '.join(f'{a:.2f},{b:.2f}' for a,b in coords)+f'" fill="{blue}"/>')
    else:
        # A rising sun and four cells: no literal inverter or battery, no bolt/stock pictogram.
        output.append(f'<path d="M28 62 A42 42 0 0 1 112 62 H96 A26 26 0 0 0 44 62Z" fill="{sun}"/>')
        # Four flat parallelogram cells create a compact, reproducible panel silhouette.
        output.append(f'<path d="M35 68 H67 L58 91 H26Z M75 68 H107 L98 91 H66Z M23 99 H55 L46 122 H14Z M63 99 H95 L86 122 H54Z" fill="{blue}"/>')
    return ''.join(output)


def logo(study: Study, mode: str = 'color', compact: bool = False) -> str:
    mono = mode in {'mono', 'negative'}
    primary = WHITE if mode == 'negative' else INK
    accent = primary if mono else BLUE
    out = [f'<g transform="translate(0 7) scale(.94)">{symbol(study, mode)}</g>']
    if study.key == 'A':
        out += [text(155, 64, 'FORALUM', 49, 800, primary, -.9), text(155, 118, 'SOLAR', 58, 800, accent, -.8)]
        if not compact:
            out.append(text(156, 149, LEMA, 12, 600, primary, 1.25))
    else:
        # A lower-density, single-line wordmark contrasts with A's stacked architecture.
        out += [text(157, 85, 'FORALUM', 46, 600, primary, .7), text(387, 85, 'SOLAR', 46, 600, accent, .7)]
        if not compact:
            out.append(text(159, 121, LEMA, 12, 500, primary, 1.5))
    return ''.join(out)


def place_logo(study: Study, x: float, y: float, width: float, mode: str = 'color', compact: bool = False) -> str:
    metric = font(study, 49 if study.key == 'A' else 46, 800 if study.key == 'A' else 600)
    right = 155 + metric.getlength('FORALUM') if study.key == 'A' else 387 + metric.getlength('SOLAR') + 4*.7
    offset = (620-right)/2 * width/620
    return f'<g transform="translate({x+offset} {y}) scale({width/620})">{logo(study, mode, compact)}</g>'


def wrapper(study: Study, content: str, width: int, height: int, title: str) -> str:
    encoded = base64.b64encode((ROOT/'fonts'/study.file).read_bytes()).decode()
    license_name = 'Manrope-OFL.txt' if study.key == 'A' else 'IBMPlexSans-OFL.txt'
    license_text = '\n'.join(line.rstrip() for line in (ROOT/'fonts'/license_name).read_text(encoding='utf-8').splitlines())
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">
<title id="title">{escape(title)} — BORRADOR NO APROBADO</title>
<metadata>{escape(license_text)}</metadata>
<defs><style>@font-face{{font-family:'{study.family}';src:url(data:font/ttf;base64,{encoded}) format('truetype');font-style:normal;font-weight:200 {study.maximum_weight};}}text{{font-family:'{study.family}',sans-serif;font-variant-numeric:tabular-nums;}}</style></defs>
{content}
</svg>'''


def section_label(y: float, number: str, title: str, subtitle: str = '') -> str:
    return text(80,y,number,17,600,BLUE,1.5)+text(132,y,title,25,600)+ (text(1520,y,subtitle,16,400,MUTED,anchor='end') if subtitle else '')


def variant_sheet(study: Study) -> str:
    out=[rect(0,0,1440,1050),text(70,65,f'FORALUM SOLAR / PROPUESTA {study.key}',20,600,BLUE,1.5),text(70,110,'Sistema de logotipos · Bocetos editables',32,600),text(70,145,'No aprobado. El original se conserva sin modificaciones.',18,400,MUTED)]
    out += [rect(70,185,1300,275,PALE,18),text(100,220,'01 · HORIZONTAL PRINCIPAL',15,600,DARK,1.1),place_logo(study,220,248,930)]
    blocks=[(70,500,'02 · COMPACTO SIN LEMA','compact'),(750,500,'03 · ISOTIPO CUADRADO','symbol'),(70,765,'04 · MONOCROMO','mono'),(750,765,'05 · NEGATIVO','negative')]
    for x,y,label,mode in blocks:
        bg=INK if mode=='negative' else WHITE
        out += [rect(x,y,620,230,bg,16,LINE if mode!='negative' else None),text(x+25,y+35,label,14,600,WHITE if mode=='negative' else MUTED,1)]
        if mode=='symbol':
            out.append(f'<g transform="translate({x+248} {y+60}) scale(.92)">{symbol(study)}</g>')
        else:
            out.append(place_logo(study,x+44,y+65,535,mode if mode in {'mono','negative'} else 'color',mode=='compact'))
    return wrapper(study,''.join(out),1440,1050,f'Propuesta {study.key} — cinco variantes')


def energy_diagram(study: Study, x: float, y: float) -> str:
    out=[rect(x,y,440,260,PALE,18),text(x+28,y+36,'TU ENERGÍA, PENSADA EN CONJUNTO',13,600,DARK,1)]
    # Brand-independent application illustration: identical in both proposals.
    out.append(f'<path d="M{x+54} {y+126} L{x+107} {y+85} L{x+160} {y+126} V{y+198} H{x+54}Z" fill="{WHITE}" stroke="{BLUE}" stroke-width="3"/>')
    out += [rect(x+95,y+151,25,47,BLUE,3),rect(x+235,y+112,73,84,WHITE,8,BLUE),rect(x+259,y+101,24,11,BLUE,2)]
    for i in range(3):out.append(rect(x+246,y+125+20*i,51,13,YELLOW,3))
    out.append(f'<path d="M{x+169} {y+151} H{x+222}" stroke="{BLUE}" stroke-width="3"/><circle cx="{x+364}" cy="{y+145}" r="29" fill="{YELLOW}"/>')
    out += [text(x+53,y+229,'VIVIENDA',12,600,DARK,1),text(x+239,y+229,'BATERÍA',12,600,DARK,1),text(x+343,y+229,'SOL',12,600,DARK,1)]
    return ''.join(out)


def web_mockup(study: Study) -> str:
    out=[rect(0,0,1440,570,WHITE,16,LINE),rect(0,0,1440,32,PALE,16)]
    out += [text(24,22,'FORALUM SOLAR · CABECERA WEB / SIMULACIÓN, NO WEB PUBLICADA',11,500,MUTED,1),place_logo(study,38,48,294,compact=True)]
    for xx,value in [(790,'Inicio'),(870,'Servicios'),(985,'Proyectos'),(1110,'Contacto')]:out.append(text(xx,94,value,17,500))
    out += [rect(1230,62,168,46,BLUE,8),text(1314,92,'Hablemos',16,600,WHITE,anchor='middle')]
    out.append(f'<path d="M0 134H1440" stroke="{LINE}"/>')
    out += [text(42,180,'ENERGÍA PARA UN FUTURO MEJOR',13,600,BLUE,1.8),paragraph(study,42,231,MAIN,825,34,600,leading=43),paragraph(study,42,386,TECH,810,17,400,MUTED,leading=25)]
    out += [rect(42,493,245,48,BLUE,8),text(164,524,'Hablemos de tu proyecto',15,600,WHITE,anchor='middle'),text(310,524,'Conocer nuestro proceso →',15,500,DARK)]
    out.append(energy_diagram(study,945,205))
    out.append(text(1165,494,'Esquema ilustrativo · no acredita prestaciones',11,400,MUTED,anchor='middle'))
    return ''.join(out)


def budget(study: Study) -> str:
    """A4 aspect ratio, fictional amounts and no real personal customer data."""
    out=[rect(0,0,840,1188,WHITE),rect(0,0,840,14,BLUE),place_logo(study,48,38,360,compact=True),text(792,67,'PRESUPUESTO',18,600,anchor='end'),text(792,95,'MUESTRA · NO VÁLIDO',12,600,BLUE,anchor='end')]
    out += [text(48,175,'PROYECTO DE EJEMPLO',11,600,BLUE,1.8),text(48,215,'Fotovoltaica y almacenamiento',29,600),text(48,245,'10 kWp / 48 kWh · Vivienda en Euskadi',16,400,MUTED)]
    out += [rect(48,280,744,112,PALE,9),text(70,307,'CLIENTE',10,600,DARK,1),text(70,336,'Cliente de ejemplo · Datos ficticios',16,500),text(70,364,'Ubicación: Euskadi · Sin dirección particular',13,400,MUTED),text(768,307,'REFERENCIA',10,600,DARK,1,anchor='end'),text(768,336,'DEMO-001',16,600,anchor='end'),text(768,364,'11/11/2026',13,400,MUTED,anchor='end')]
    out.append(paragraph(study,48,432,MAIN,744,20,500,leading=27))
    out += [rect(48,515,744,45,INK,5),text(65,544,'CONCEPTO',12,600,WHITE,1),text(650,544,'UD.',12,600,WHITE,1,anchor='end'),text(773,544,'IMPORTE',12,600,WHITE,1,anchor='end')]
    rows=[('Paneles fotovoltaicos · 10 kWp','1','5.600,00 €'),('Inversor y protecciones','1','2.800,00 €'),('Almacenamiento · 48 kWh','1','11.000,00 €'),('Montaje y tramitación','1','3.600,00 €')]
    for i,(label,units,amount) in enumerate(rows):
        yy=560+i*52
        if i%2==0:out.append(rect(48,yy,744,52,PALE))
        out += [text(65,yy+33,label,15,400),text(650,yy+33,units,15,400,anchor='end'),text(773,yy+33,amount,15,500,anchor='end')]
    out += [text(520,807,'SUMA ILUSTRATIVA',12,600,MUTED),text(773,842,'23.000,00 €',30,600,BLUE,anchor='end'),text(773,867,'Impuestos no calculados. No constituye oferta.',11,400,MUTED,anchor='end')]
    out += [rect(48,901,744,107,PALE,9),text(67,929,'ACOMPAÑAMIENTO',11,600,DARK,1),paragraph(study,67,953,'Solicitud · instalación · legalización · trámites para el cobro. Condiciones por servicio; concesión e importe de ayudas no garantizados.',706,13,400,MUTED,leading=19)]
    out += [text(48,1057,'IMPORTES INVENTADOS EXCLUSIVAMENTE PARA EVALUAR EL DISEÑO.',11,600,DARK),text(48,1080,'Sin validez comercial. No contiene condiciones ni garantías verificadas.',11,400,MUTED),text(48,1125,'Foralum Solar · +34 623 191 321 · ventas@foralumsolar.es',12,500),text(48,1153,'foralumsolar.es · Borrador de identidad, pendiente de aprobación',11,400,MUTED)]
    return ''.join(out)


def presentation(study: Study) -> str:
    out=[rect(0,0,1600,3200),text(80,69,f'FORALUM SOLAR  /  PROPUESTA {study.key}',18,600,BLUE,2),text(80,136,study.concept,54,600),text(80,175,study.subtitle,22,400,MUTED),text(1520,69,'BOCETO · NO APROBADO',16,600,MUTED,1,anchor='end')]
    out += [rect(80,210,1440,280,PALE,20),place_logo(study,320,235,980)]
    # Four variants below principal. Layout dimensions are identical for both routes.
    variants=[(80,530,'COMPACTO SIN LEMA','compact'),(820,530,'ISOTIPO CUADRADO','symbol'),(80,765,'MONOCROMO','mono'),(820,765,'NEGATIVO','negative')]
    for x,y,label,mode in variants:
        out += [rect(x,y,700,205,INK if mode=='negative' else WHITE,14,LINE if mode!='negative' else None),text(x+24,y+32,label,13,600,WHITE if mode=='negative' else MUTED,1.3)]
        if mode=='symbol':out.append(f'<g transform="translate({x+290} {y+49}) scale(.95)">{symbol(study)}</g>')
        else:out.append(place_logo(study,x+70,y+55,560,mode if mode in {'mono','negative'} else 'color',mode=='compact'))
    out.append(section_label(1030,'01','Tipografía',study.family+' · SIL OFL 1.1'))
    out += [text(80,1100,study.family,43,600),text(80,1156,'Instalación cuidada. Energía bien acompañada.',31,600),text(80,1205,'ÁÉÍÓÚ · áéíóú · Ññ · Üü · Euskadi · Eskoriatza · Plentzia',23,400,MUTED),text(80,1253,'10 kWp   48 kWh   0123456789   € / %',27,500,DARK),paragraph(study,80,1300,BENEFIT,1440,22,400,MUTED,leading=31)]
    out.append(section_label(1405,'02','Cabecera web','Mismo contenido y dimensiones en A y B'))
    out.append(f'<g transform="translate(80 1440)">{web_mockup(study)}</g>')
    out.append(section_label(2085,'03','Presupuesto comercial A4','Importes ficticios · No es una oferta'))
    out.append(f'<g transform="translate(80 2120) scale(.83)">{budget(study)}</g>')
    out += [text(840,2160,'04  IDENTIDAD COMPACTA',20,600,BLUE,1.2),text(840,2205,'Avatar · favicon · perfil de empresa',22,500)]
    out += [rect(840,2240,240,240,PALE,24),f'<g transform="translate(874 2268) scale(1.25)">{symbol(study)}</g>',rect(1130,2240,390,240,WHITE,18,LINE),text(1155,2280,'FAVICON REAL · 32 × 32 px',13,600,MUTED,1)]
    out += [f'<g transform="translate(1168 2320) scale({32/140})">{symbol(study)}</g>',text(1220,2344,'Escala 1:1',14,400,MUTED),f'<g transform="translate(1360 2300) scale({96/140})">{symbol(study)}</g>',text(1370,2427,'Ampliación ×3',12,400,MUTED)]
    out += [text(840,2525,'PERFIL DE EMPRESA',13,600,MUTED,1.4),f'<circle cx="925" cy="2630" r="76" fill="{PALE}"/>',f'<g transform="translate(865 2570) scale(.84)">{symbol(study)}</g>',text(1030,2610,'Foralum Solar',27,600),text(1030,2648,'Fotovoltaica y almacenamiento',17,400,MUTED),text(1030,2679,'Euskadi · Contacto y acompañamiento',16,400,MUTED)]
    out += [text(840,2760,'UNA PALETA. DOS DIRECCIONES.',13,600,DARK,1.5)]
    for i,color in enumerate([BLUE,DARK,INK,PALE,YELLOW,WHITE]):
        xx=840+i*111
        out += [rect(xx,2790,95,56,color,6,LINE if color==WHITE else None),text(xx,2873,color,12,500,MUTED)]
    out += [paragraph(study,840,2930,'Los mensajes de posicionamiento son comunes. No se modifica la web ni la identidad vigente. Elegir una dirección no equivale a aprobar todavía el arte final.',680,19,400,MUTED,leading=28),text(80,3160,'FASE DE DISEÑO Y COMPARACIÓN · 11/11/2026 · SIN IMPLANTACIÓN',13,500,MUTED,1.5),text(1520,3160,f'{study.key} / 02',15,600,BLUE,anchor='end')]
    return wrapper(study,''.join(out),1600,3200,f'Propuesta {study.key} — {study.concept}')


def main() -> None:
    for study in STUDIES:
        folder=ROOT/f'proposal_{study.key}'
        folder.mkdir(exist_ok=True)
        (folder/'logos.svg').write_text(variant_sheet(study),encoding='utf-8')
        (folder/'presentation.svg').write_text(presentation(study),encoding='utf-8')
        for name,mode,compact in [('horizontal','color',False),('compact','color',True),('monochrome','mono',True),('negative','negative',True)]:
            content=logo(study,mode,compact)
            (folder/f'{name}.svg').write_text(wrapper(study,content,620,165,f'{study.key} — {name}'),encoding='utf-8')
        for name,size in [('isotype',140),('favicon',32),('avatar',512),('profile',512)]:
            content=symbol(study)
            if name in {'avatar','profile'}:
                content=rect(0,0,140,140,PALE,20)+f'<g transform="translate(12 12) scale(.83)">{content}</g>'
            content=f'<g transform="scale({size/140})">{content}</g>'
            (folder/f'{name}.svg').write_text(wrapper(study,content,size,size,f'{study.key} — {name}'),encoding='utf-8')
        (folder/'web-header.svg').write_text(wrapper(study,web_mockup(study),1440,570,f'{study.key} — cabecera web'),encoding='utf-8')
        (folder/'budget-a4.svg').write_text(wrapper(study,budget(study),840,1188,f'{study.key} — presupuesto A4').replace('width="840" height="1188"','width="210mm" height="297mm"',1),encoding='utf-8')
    print('Generated two proposal families, each with editable logos, presentation and matched applications.')


if __name__=='__main__':
    main()
