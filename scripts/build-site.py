#!/usr/bin/env python3
"""Build crawlable static HTML from the site's JSON content. Python standard library only."""
from pathlib import Path
from html import escape as esc
import json
import argparse
from urllib.parse import quote
from content_markup import highlight_campaign
from site_data import Project, Photo, load_projects, project_photos, address_text, format_capacity, resolve_tokens


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
ROOT = parser.parse_args().root.resolve()
def read(name: str) -> dict | list: return json.loads((ROOT / 'assets/config' / name).read_text())
def e(value: object) -> str: return esc(str(value), quote=True)
company = read('es.company.json')
context = {**company, 'area_upper': company['area_served'].upper()}
company = resolve_tokens(company, context)
services = resolve_tokens(read('es.services.json'), context)
news = resolve_tokens(read('es.news.json'), context)['sections'][0]['details'][0]
photos = read('image-manifest.json')
DOMAIN = company['computed']['canonical_url'].rstrip('/')
EVE = news['source_url']
contact = company['contact_info']
PHONE_RAW = ''.join(character for character in contact['phone'] if character.isdigit())
PHONE_HREF = 'tel:+' + PHONE_RAW
WA = 'https://wa.me/' + PHONE_RAW + '?text=' + quote(contact['whatsapp_text'], safe='')
locations = load_projects(ROOT)
for project in locations:
 items = project_photos(photos, project)
 if not items or project.cover not in {p['image'] for p in items} or set(project.groups) != {p['group'] for p in items}:
  raise ValueError(f'Invalid photos, groups or cover for {project.slug}')
proposal = company['proposal']
PV = format_capacity(proposal['pv_kwp'])
BATTERY = format_capacity(proposal['battery_kwh'])
YEAR = company['installation_year']

def picture(item: Photo, alt: str, eager: bool = False) -> str:
 return f'<img src="/{e(item["image"])}" alt="{e(alt)}" width="{item["width"]}" height="{item["height"]}" loading="{"eager" if eager else "lazy"}" decoding="async">'

def header() -> str:
 return f'''<a class="skip-link" href="#main">Saltar al contenido</a><header class="site-header"><div class="container header-inner"><a class="brand" href="/" aria-label="{e(company['brand']['name'])} — Inicio"><img src="/{e(company['brand']['logo_src'])}" width="360" height="108" alt="{e(company['brand']['logo_alt'])}"></a><button class="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Abrir menú" hidden>Menú</button><nav id="site-nav" aria-label="Navegación principal"><a href="/#home">Inicio</a><a href="/#about">Nosotros</a><a href="/#services">Servicios</a><a href="/#projects">Proyectos</a><a href="/#news">{e(company["campaign"]["name"])}</a><a class="nav-contact" href="/#contact">Hablemos</a></nav></div></header>'''

def footer() -> str:
 addresses=''.join(f'<div><strong>{e(x["label"])}</strong><p>{e(address_text(x["address"]))}</p></div>' for x in company['locations'])
 return f'''<footer><div class="container footer-grid"><div><strong>{e(company['brand']['title'])}</strong><p>{e(company['footer']['company_text'])}</p><a href="{e(PHONE_HREF)}">{e(contact['phone'])}</a><br><a href="mailto:{e(contact['email'])}">{e(contact['email'])}</a></div>{addresses}</div><div class="container copyright">{e(company['footer']['copyright'])}</div></footer>'''

def shell(title: str, description: str, path: str, body: str, image: str, kind: str = 'WebPage', crumbs: list[tuple[str, str]] | None = None) -> str:
 url=DOMAIN+path
 business={'@type':'LocalBusiness','@id':DOMAIN+'/#organization','name':company['brand']['name'],'url':DOMAIN+'/','telephone':'+'+PHONE_RAW,'email':contact['email'],'logo':DOMAIN+'/'+company['brand']['logo_src'],'areaServed':{'@type':'AdministrativeArea','name':company['area_served']},'address':{'@type':'PostalAddress',**company['locations'][0]['address']}}
 page={'@type':kind,'@id':url+'#page','url':url,'name':title,'description':description,'inLanguage':'es','publisher':{'@id':DOMAIN+'/#organization'}}
 page['mentions']={'@type':'Thing','name':company['campaign']['name'],'url':EVE}
 graph=[business,page]
 if crumbs:
  graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':name,'item':DOMAIN+link} for i,(name,link) in enumerate(crumbs,1)]})
 ld=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<',r'\u003c')
 content=highlight_campaign(header()+'<main id="main">'+body+'</main>'+footer(), company['campaign']['name'])
 return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#eaf6ff"><title>{e(title)}</title><meta name="description" content="{e(description)}"><link rel="canonical" href="{e(url)}"><meta property="og:type" content="website"><meta property="og:site_name" content="{e(company['brand']['name'])}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{e(url)}"><meta property="og:image" content="{DOMAIN}/{e(image)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(description)}"><meta name="twitter:image" content="{DOMAIN}/{e(image)}"><link rel="icon" type="image/webp" href="/{e(company['brand']['logo_src'])}"><link rel="stylesheet" href="/assets/css/site.css"><script type="application/ld+json">{ld}</script><script src="/assets/js/site.js" defer></script></head><body>{content}<dialog id="photo-dialog" aria-label="Fotografía del proyecto"><button type="button" class="dialog-close" aria-label="Cerrar fotografía">Cerrar ×</button><img alt=""></dialog></body></html>'''

def local_photos(project: Project) -> list[Photo]:
 return project_photos(photos, project)
def gallery(items: list[Photo], name: str) -> str:
 return '<div class="gallery">'+''.join(f'<a href="/{e(p["image"])}" data-photo aria-label="Ampliar fotografía {i} de {e(name)}">{picture(p,f"Instalación fotovoltaica en {e(name)}, fotografía {i}")}</a>' for i,p in enumerate(items,1))+'</div>'

def local_card(project: Project) -> str:
 slug,name,subtitle = project.slug,project.name,project.subtitle
 items=local_photos(project)
 cover=next(p for p in items if p['image']==project.cover)
 return f'<article class="project-card"><a href="/proyectos/{slug}/">{picture(cover,f"Proyecto fotovoltaico de Foralum Solar en {e(name)}")}<div class="card-body"><span class="eyebrow">{"DOS INSTALACIONES" if len(project.groups)==2 else str(len(project.groups))+" INSTALACIONES" if len(project.groups)>1 else "PROYECTO REAL"}</span><h3>{e(name)} <span aria-hidden="true">↗</span></h3><p>{e(subtitle)}</p><span class="text-link">Ver el proyecto</span></div></a></article>'

cards=''.join(local_card(loc) for loc in locations)
hero=next(p for p in photos if p['image']==company['hero']['image'])
service_cards=''.join(f'<article class="card"><span class="service-number">0{i}</span><h3>{e(s["name"])}</h3><p>{e(s["description"])}</p><p class="muted">{e(s["briefing"])}</p></article>' for i,s in enumerate(services['sections'][0]['details'],1))
process=''.join(f'<li><span class="step-number">{i}</span><div><h3>{e(step["title"])}</h3><p>{e(step["description"])}</p></div></li>' for i,step in enumerate(company['workflow'],1))
faq=''.join(f'<details class="aid-question"><summary>{e(item["question"])}</summary><p>{e(item["answer"])}</p></details>' for item in company['campaign']['faq'])
legacy=read('es.projects.json')
extra=''
for section in legacy['sections']:
 if not section['details']: continue
 extra+=f'<details class="archive"><summary>{e(section["name"])}</summary><div class="gallery">'+''.join(f'<a href="/{e(d["image"].split("?")[0])}" data-photo><img src="/{e(d["image"])}" alt="{e(d["alt"])}" width="640" height="480" loading="lazy"></a>' for d in section['details'])+'</div></details>'
body=f'''<section class="hero" id="home"><div class="container hero-grid"><div><p class="eyebrow">{e(company['hero']['eyebrow'])}</p><h1>{e(company['hero']['title_prefix'])} <span>{e(company['hero']['title_highlight'])}</span></h1><p class="lead">{e(company['hero']['lead'])}</p><div class="package"><div><strong>{PV} <small>kWp</small></strong><span>Paneles fotovoltaicos</span></div><span class="plus">+</span><div><strong>{BATTERY} <small>kWh</small></strong><span>Almacenamiento en baterías</span></div></div><p class="package-note">Nuestra propuesta estándar, adaptada tras estudiar tu vivienda.</p><div class="actions"><a class="btn" href="{WA}">Solicitar mi subvención Eguzki Hotz ↗</a><a class="btn secondary" href="#process">Así trabajamos</a></div><p class="fine">Solicitud gratuita · Decides después de la aprobación · Sin compromiso</p></div><figure class="hero-photo">{picture(hero,company['hero']['image_alt'],True)}<figcaption><span class="live-dot"></span> {e(company['hero']['caption'])}</figcaption><div class="photo-badge">Tu energía.<br><strong>En el orden correcto.</strong></div></figure></div></section>
<div class="trust-bar"><div class="container"><span>Primeras marcas</span><span>Backup con conmutador manual</span><span>Gestión integral de ayudas</span><span>En todo {e(company["area_served"])}</span></div></div>
<section class="section" id="process"><div class="container split"><div class="section-intro"><p class="eyebrow">PRIMERO LA AYUDA. DESPUÉS, TU DECISIÓN.</p><h2>Un proceso claro.<br>Sin dar el salto a ciegas.</h2><p>Te acompañamos desde la solicitud hasta la instalación en marcha. Tú decides cuándo dar el siguiente paso.</p><a class="text-link" href="#contact">Cuéntanos tu proyecto ↗</a></div><ol class="steps">{process}</ol></div></section>
<section class="section pale" id="about"><div class="container split"><div><p class="eyebrow">{e(company["brand"]["title"])}</p><h2>Bien diseñada.<br>Bien instalada.<br>Hecha para durar.</h2></div><div><p class="lead">Experiencia real en Eskoriatza, Plentzia, Durango y alrededores. Ahora, a tu lado en todo {e(company["area_served"])}.</p><p>Trabajamos con primeras marcas, cableado sobredimensionado y una gestión de carga y descarga de baterías orientada a prolongar la vida útil de la instalación.</p><p>Diseñamos cada solución según el consumo y las características de tu vivienda. No prometemos una subvención: preparamos bien tu expediente y te acompañamos en el proceso.</p></div></div></section>
<section class="section" id="services"><div class="container"><p class="eyebrow">MÁS QUE PANELES</p><h2>Tu casa, tus baterías y tu coche.</h2><p class="section-lead">{e(services['lead'])}</p><div class="grid services">{service_cards}</div></div></section>
<section class="section pale" id="projects"><div class="container"><div class="section-heading"><div><p class="eyebrow">CERCA DE TI</p><h2>Ya hemos instalado<br>en tu entorno.</h2></div><p>Proyectos reales, fotografías propias.<br>Descubre cómo trabajamos en cada localidad.</p></div><div class="grid projects">{cards}</div><div class="other-projects"><h3>También trabajamos en otros entornos</h3>{extra}</div></div></section>
<section class="section" id="news"><div class="container"><p class="eyebrow">NOTICIAS Y AYUDAS</p><div class="news-panel"><div><time datetime="{e(news['date'])}">Actualizado el {e(news['date_label'])}</time><h2>{e(news['name'])}</h2><p>{e(news['description'])}</p><p>{e(news['briefing'])}</p><a class="text-link" href="{e(EVE)}">Consultar bases y estado en el EVE ↗</a></div><aside><span class="eyebrow">¿CÓMO EMPEZAMOS?</span><h3>Primero, estudiamos tu caso.</h3><p>La elegibilidad y los importes dependen del proyecto y de las condiciones de la convocatoria.</p><a class="btn" href="{WA}">Consultar mi caso ↗</a></aside></div><div class="aid-faq"><h3>Dudas sobre {e(company["campaign"]["name"])}</h3>{faq}</div></div></section>
<section class="section contact-section" id="contact"><div class="container split"><div><p class="eyebrow">HABLEMOS SIN COMPROMISO</p><h2>Tu instalación en {e(company["area_served"])}<br>empieza aquí.</h2><p>Planificamos instalaciones para {YEAR}. Cuéntanos dónde está tu vivienda y qué necesitas.</p><div class="actions"><a class="btn" href="{WA}">Escribir por WhatsApp ↗</a></div><p><a href="{e(PHONE_HREF)}">{e(contact['phone'])}</a><br><a href="mailto:{e(contact['email'])}">{e(contact['email'])}</a></p></div><form action="{e(company['forms']['contact_action'])}" method="post" class="contact-form card"><h3>Cuéntanos tu proyecto</h3><label>Nombre<input name="name" autocomplete="name" required></label><label>Teléfono<input type="tel" name="phone" autocomplete="tel"></label><label>Email<input type="email" name="email" autocomplete="email" required></label><label>Localidad y mensaje<textarea name="message" rows="4" required></textarea></label><input type="hidden" name="_subject" value="{e(company['forms']['contact_subject'])}"><p class="fine">No incluyas documentación personal ni expedientes en este formulario. El envío se procesa mediante Formspree.</p><button type="submit" class="btn">Enviar consulta ↗</button></form></div></section>'''
(ROOT/'index.html').write_text(shell(company['meta']['title'],company['meta']['description'],'/',body,hero['image']))
for project in locations:
 slug,name,subtitle,description = project.slug,project.name,project.subtitle,project.description
 pv,battery = format_capacity(project.pv_kwp),format_capacity(project.battery_kwh)
 items=local_photos(project)
 multiple = len(project.groups)>1
 if multiple:
  images=''.join(f'<section class="project-group"><h2>Instalación {group} en {e(name)}</h2><p>{pv} kWp de paneles fotovoltaicos y {battery} kWh de baterías.</p>{gallery([p for p in items if p["group"]==group],name+" — instalación "+str(group))}</section>' for group in project.groups)
 else: images=gallery(items,name)
 localbody=f'''<div class="container local-page"><nav class="breadcrumbs" aria-label="Ruta de navegación"><a href="/">Inicio</a> / <a href="/#projects">Proyectos</a> / <span aria-current="page">{e(name)}</span></nav><p class="eyebrow">PROYECTOS REALES · TODO {e(company["area_served"].upper())}</p><h1>{"Instalaciones fotovoltaicas" if multiple else "Instalación fotovoltaica"}<br>en {e(name)}</h1><p class="lead">{e(subtitle)}</p><div class="project-facts"><span><strong>{pv} kWp</strong> Fotovoltaica{" por instalación" if multiple else ""}</span><span><strong>{battery} kWh</strong> Baterías{" por instalación" if multiple else ""}</span><span>{"Sistema "+project.phase if project.phase else ("Dos instalaciones" if len(project.groups)==2 else str(len(project.groups))+" instalaciones") if multiple else "Con respaldo ante apagones"}</span></div><p class="project-description">{e(description)}</p>{images}<section class="local-cta pale"><p class="eyebrow">AYUDAS {e(company["campaign"]["name"].upper())}</p><h2>¿Estás en {e(name)} o alrededores?</h2><p>Instalamos en todo {e(company["area_served"])}. Consulta nuestra propuesta de fotovoltaica y baterías para {YEAR} y la tramitación gratuita de ayudas Eguzki Hotz para nuestras instalaciones, sin compromiso de instalar.</p><div class="actions"><a class="btn" href="{WA}">Consultar mi instalación ↗</a><a class="text-link" href="/#news">Ayudas {e(company["campaign"]["name"])}</a></div><p class="fine">Ayudas sujetas a elegibilidad y resolución. Backup con conmutador manual; autonomía según carga, potencia y configuración.</p></section><nav aria-label="Otros proyectos"><h2>Más proyectos en {e(company["area_served"])}</h2><div class="local-links">{''.join(f'<a href="/proyectos/{s}/">{e(n)} ↗</a>' for s,n in [(loc.slug,loc.name) for loc in locations] if s!=slug)}</div></nav></div>'''
 target=ROOT/'proyectos'/slug/'index.html';target.parent.mkdir(parents=True,exist_ok=True)
 target.write_text(shell(f'Placas solares en {name}: {pv} kWp y {battery} kWh | {company["brand"]["name"]}',f'Proyecto real de {company["brand"]["name"]} en {name}: fotovoltaica de {pv} kWp y baterías de {battery} kWh. Fotografías propias'+(' Sistema '+project.phase+'.' if project.phase else '')+' Consulta ayudas '+company['campaign']['name']+' para tu próxima instalación.',f'/proyectos/{slug}/',localbody,items[-1]['image'],crumbs=[('Inicio','/'),('Proyectos','/#projects'),(name,f'/proyectos/{slug}/')]))
urls=['/']+[f'/proyectos/{loc.slug}/' for loc in locations]
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{DOMAIN}{path}</loc></url>\n' for path in urls)+'</urlset>\n')
(ROOT/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
print(f'Built homepage, {len(locations)} local project pages and sitemap.')
