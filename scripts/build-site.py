#!/usr/bin/env python3
"""Build crawlable static HTML from the site's JSON content. Python standard library only."""
from pathlib import Path
from html import escape as esc
import json

ROOT = Path(__file__).resolve().parents[1]
def read(name): return json.loads((ROOT / 'assets/config' / name).read_text())
def e(value): return esc(str(value), quote=True)
company = read('es.company.json')
services = read('es.services.json')
news = read('es.news.json')['sections'][0]['details'][0]
photos = read('image-manifest.json')
DOMAIN = 'https://foralumsolar.es'
EVE = 'https://www.eve.eus/programa-de-ayudas/eguzki-hotz-programa-de-ayudas-a-la-generacion-electrica-para-autoconsumo-y-la-electrificacion-de-los-consumos-termicos-mediante-energias-renovables/'
WA = 'https://wa.me/34623191321?text=Hola%2C%20quiero%20informacion%20sobre%20fotovoltaica%20y%20Eguzki%20Hotz'
locations = [
 ('durango','Durango','Durango','Cubierta y equipos: del panel a la monitorización','Las fotografías documentan los paneles en cubierta, el inversor, el cableado y la pantalla de monitorización.'),
 ('ermua','Ermua','Ermua','Fotovoltaica con sistema trifásico','Una instalación trifásica con almacenamiento. La galería muestra los equipos y el cuadro eléctrico de este proyecto.'),
 ('eskoriatza','Eskoriatza','Eskoriatza','Dos instalaciones, dos proyectos reales','Presentamos por separado dos instalaciones realizadas en Eskoriatza. Ambas cuentan con 10 kWp de fotovoltaica y 48 kWh de baterías.'),
 ('mallabia','Mallabia','Mallabia','Autoconsumo para una vivienda','La galería recoge la vivienda y los equipos instalados para gestionar su energía solar.'),
 ('maruri-jatabe','Maruri-Jatabe','Maruri','Paneles sobre estructura en terreno','Este proyecto combina paneles sobre una estructura en el terreno con los equipos y protecciones que se muestran en la galería.'),
 ('plentzia','Plentzia','Plentzia','Fotovoltaica y recarga de vehículo eléctrico','Las fotografías muestran los equipos de la instalación y el punto de recarga de vehículo eléctrico.')]

def picture(item, alt, eager=False):
 return f'<img src="/{e(item["image"])}" alt="{e(alt)}" width="{item["width"]}" height="{item["height"]}" loading="{"eager" if eager else "lazy"}" decoding="async">'

def header():
 return '''<a class="skip-link" href="#main">Saltar al contenido</a><header class="site-header"><div class="container header-inner"><a class="brand" href="/" aria-label="Foralum Solar — Inicio"><img src="/assets/img/brand/foralum-azul.webp" width="360" height="108" alt="Foralum Solar. Energía para un futuro mejor"></a><button class="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Abrir menú" hidden>Menú</button><nav id="site-nav" aria-label="Navegación principal"><a href="/#home">Inicio</a><a href="/#about">Nosotros</a><a href="/#services">Servicios</a><a href="/#projects">Proyectos</a><a href="/#news">Noticias</a><a class="nav-contact" href="/#contact">Hablemos</a></nav></div></header>'''

def footer():
 addresses=''.join(f'<div><strong>{e(x["label"])}</strong><p>{e(x["contact_line"])}</p></div>' for x in company['locations'])
 return f'''<footer><div class="container footer-grid"><div><strong>FORALUM SOLAR</strong><p>{e(company['footer']['company_text'])}</p><a href="tel:+34623191321">+34 623 191 321</a><br><a href="mailto:ventas@foralumsolar.es">ventas@foralumsolar.es</a></div>{addresses}</div><div class="container copyright">{e(company['footer']['copyright'])}</div></footer>'''

def shell(title, description, path, body, image, kind='WebPage', crumbs=None):
 url=DOMAIN+path
 business={'@type':'LocalBusiness','@id':DOMAIN+'/#organization','name':'Foralum Solar','url':DOMAIN+'/','telephone':'+34623191321','email':'ventas@foralumsolar.es','logo':DOMAIN+'/assets/img/brand/foralum-azul.webp','areaServed':{'@type':'AdministrativeArea','name':'Euskadi'},'address':{'@type':'PostalAddress','streetAddress':'Ronda Sur 29','postalCode':'16200','addressLocality':'Motilla del Palancar','addressRegion':'Cuenca','addressCountry':'ES'}}
 page={'@type':kind,'@id':url+'#page','url':url,'name':title,'description':description,'inLanguage':'es','publisher':{'@id':DOMAIN+'/#organization'}}
 graph=[business,page]
 if crumbs:
  graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':name,'item':DOMAIN+link} for i,(name,link) in enumerate(crumbs,1)]})
 ld=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<','\\u003c')
 return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#eaf6ff"><title>{e(title)}</title><meta name="description" content="{e(description)}"><link rel="canonical" href="{url}"><meta property="og:type" content="website"><meta property="og:site_name" content="Foralum Solar"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/{e(image)}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" type="image/webp" href="/assets/img/brand/foralum-azul.webp"><link rel="stylesheet" href="/assets/css/site.css"><script type="application/ld+json">{ld}</script><script src="/assets/js/site.js" defer></script></head><body>{header()}<main id="main">{body}</main>{footer()}<dialog id="photo-dialog" aria-label="Fotografía del proyecto"><button type="button" class="dialog-close" aria-label="Cerrar fotografía">Cerrar ×</button><img alt=""></dialog></body></html>'''

def local_photos(folder): return [p for p in photos if '/'+folder+'/' in p['image']]
def gallery(items,name):
 return '<div class="gallery">'+''.join(f'<a href="/{e(p["image"])}" data-photo aria-label="Ampliar fotografía {i} de {e(name)}">{picture(p,f"Instalación fotovoltaica en {name}, fotografía {i}")}</a>' for i,p in enumerate(items,1))+'</div>'

def local_card(slug,name,folder,subtitle,description):
 items=local_photos(folder)
 # Prefer wide panels for the overview where available.
 cover=next((p for p in items if 'fotovoltaica-05' in p['image']),items[-1]) if slug=='eskoriatza' else items[-1]
 return f'<article class="project-card"><a href="/proyectos/{slug}/">{picture(cover,f"Proyecto fotovoltaico de Foralum Solar en {name}")}<div class="card-body"><span class="eyebrow">{"DOS INSTALACIONES" if slug=="eskoriatza" else "PROYECTO REAL"}</span><h3>{name} <span aria-hidden="true">↗</span></h3><p>{subtitle}</p><span class="text-link">Ver el proyecto</span></div></a></article>'

cards=''.join(local_card(*loc) for loc in locations)
hero=next(p for p in photos if 'Eskoriatza/' in p['image'] and p['source'].endswith('16-6.jpeg'))
service_cards=''.join(f'<article class="card"><span class="service-number">0{i}</span><h3>{e(s["name"])}</h3><p>{e(s["description"])}</p><p class="muted">{e(s["briefing"])}</p></article>' for i,s in enumerate(services['sections'][0]['details'],1))
steps=[('Solicitamos tu ayuda','Preparamos y tramitamos tu solicitud de subvención de forma gratuita. Sin compromiso de instalar.'),('Tú decides','Cuando se apruebe la ayuda, decides si instalas el sistema o si renuncias. Sin compromiso.'),('Anticipo y materiales','Si decides instalar, realizas el primer pago y comenzamos el acopio de materiales. Acordamos contigo la fecha de inicio.'),('Una semana en tu casa','Desde que comenzamos, solemos trabajar de lunes a viernes. Plazo aproximado, según las condiciones del proyecto.'),('Probamos y legalizamos','Con el sistema funcionando, hacemos las pruebas y gestionamos la legalización y la compensación de excedentes. Estos trámites tienen plazos propios.')]
process=''.join(f'<li><span class="step-number">{i}</span><div><h3>{title}</h3><p>{text}</p></div></li>' for i,(title,text) in enumerate(steps,1))
legacy=read('es.projects.json')
extra=''
for section in legacy['sections'][:2]:
 extra+=f'<details class="archive"><summary>{e(section["name"])}</summary><div class="gallery">'+''.join(f'<a href="/{e(d["image"].split("?")[0])}" data-photo><img src="/{e(d["image"])}" alt="{e(d["alt"])}" width="640" height="480" loading="lazy"></a>' for d in section['details'])+'</div></details>'
body=f'''<section class="hero" id="home"><div class="container hero-grid"><div><p class="eyebrow">TODO EUSKADI · INSTALACIONES EN 2027</p><h1>Ya están disponibles las ayudas <span>Eguzki Hotz</span></h1><p class="lead">{e(company['hero']['lead'])}</p><div class="package"><div><strong>10 <small>kWp</small></strong><span>Paneles fotovoltaicos</span></div><span class="plus">+</span><div><strong>48 <small>kWh</small></strong><span>Almacenamiento en baterías</span></div></div><p class="package-note">Nuestra propuesta estándar, adaptada tras estudiar tu vivienda.</p><div class="actions"><a class="btn" href="{WA}">Solicitar mi ayuda gratis ↗</a><a class="btn secondary" href="#process">Así trabajamos</a></div><p class="fine">Solicitud gratuita · Decides después de la aprobación · Sin compromiso</p></div><figure class="hero-photo">{picture(hero,company['hero']['image_alt'],True)}<figcaption><span class="live-dot"></span> Instalación real · Eskoriatza</figcaption><div class="photo-badge">Tu energía.<br><strong>En el orden correcto.</strong></div></figure></div></section>
<div class="trust-bar"><div class="container"><span>Primeras marcas</span><span>Backup con conmutador</span><span>Gestión integral de ayudas</span><span>En todo Euskadi</span></div></div>
<section class="section" id="process"><div class="container split"><div class="section-intro"><p class="eyebrow">PRIMERO LA AYUDA. DESPUÉS, TU DECISIÓN.</p><h2>Un proceso claro.<br>Sin dar el salto a ciegas.</h2><p>Te acompañamos desde la solicitud hasta la instalación en marcha. Tú decides cuándo dar el siguiente paso.</p><a class="text-link" href="#contact">Cuéntanos tu proyecto ↗</a></div><ol class="steps">{process}</ol></div></section>
<section class="section pale" id="about"><div class="container split"><div><p class="eyebrow">FORALUM SOLAR</p><h2>Bien diseñada.<br>Bien instalada.<br>Hecha para durar.</h2></div><div><p class="lead">Experiencia real en Eskoriatza, Plentzia, Durango y alrededores. Ahora, a tu lado en todo Euskadi.</p><p>Trabajamos con primeras marcas, cableado sobredimensionado y una gestión de carga y descarga de baterías orientada a prolongar la vida útil de la instalación.</p><p>Diseñamos cada solución según el consumo y las características de tu vivienda. No prometemos una subvención: preparamos bien tu expediente y te acompañamos en el proceso.</p></div></div></section>
<section class="section" id="services"><div class="container"><p class="eyebrow">MÁS QUE PANELES</p><h2>Tu casa, tus baterías y tu coche.</h2><p class="section-lead">{e(services['lead'])}</p><div class="grid services">{service_cards}</div></div></section>
<section class="section pale" id="projects"><div class="container"><div class="section-heading"><div><p class="eyebrow">CERCA DE TI</p><h2>Ya hemos instalado<br>en tu entorno.</h2></div><p>Proyectos reales, fotografías propias.<br>Descubre cómo trabajamos en cada localidad.</p></div><div class="grid projects">{cards}</div><div class="other-projects"><h3>También trabajamos en otros entornos</h3>{extra}</div></div></section>
<section class="section" id="news"><div class="container"><p class="eyebrow">NOTICIAS Y AYUDAS</p><div class="news-panel"><div><time datetime="2026-11-11">Actualizado el 11 de noviembre de 2026</time><h2>{e(news['name'])}</h2><p>{e(news['description'])}</p><p>{e(news['briefing'])}</p><a class="text-link" href="{EVE}">Consultar bases y estado en el EVE ↗</a></div><aside><span class="eyebrow">¿CÓMO EMPEZAMOS?</span><h3>Primero, estudiamos tu caso.</h3><p>La elegibilidad y los importes dependen del proyecto y de las condiciones de la convocatoria.</p><a class="btn" href="{WA}">Consultar mi caso ↗</a></aside></div></div></section>
<section class="section contact-section" id="contact"><div class="container split"><div><p class="eyebrow">HABLEMOS SIN COMPROMISO</p><h2>Tu instalación en Euskadi<br>empieza aquí.</h2><p>Planificamos instalaciones para 2027. Cuéntanos dónde está tu vivienda y qué necesitas.</p><div class="actions"><a class="btn" href="{WA}">Escribir por WhatsApp ↗</a></div><p><a href="tel:+34623191321">+34 623 191 321</a><br><a href="mailto:ventas@foralumsolar.es">ventas@foralumsolar.es</a></p></div><form action="{e(company['forms']['contact_action'])}" method="post" class="contact-form card"><h3>Cuéntanos tu proyecto</h3><label>Nombre<input name="name" autocomplete="name" required></label><label>Teléfono<input type="tel" name="phone" autocomplete="tel"></label><label>Email<input type="email" name="email" autocomplete="email" required></label><label>Localidad y mensaje<textarea name="message" rows="4" required></textarea></label><input type="hidden" name="_subject" value="Consulta Foralum Solar — Euskadi"><p class="fine">No incluyas documentación personal ni expedientes en este formulario. El envío se procesa mediante Formspree.</p><button type="submit" class="btn">Enviar consulta ↗</button></form></div></section>'''
(ROOT/'index.html').write_text(shell(company['meta']['title'],company['meta']['description'],'/',body,hero['image']))
for slug,name,folder,subtitle,description in locations:
 items=local_photos(folder)
 if slug=='eskoriatza':
  images=''.join(f'<section class="project-group"><h2>Instalación {group} en Eskoriatza</h2><p>10 kWp de paneles fotovoltaicos y 48 kWh de baterías.</p>{gallery([p for p in items if p["group"]==group],name+" — instalación "+str(group))}</section>' for group in (1,2))
 else: images=gallery(items,name)
 localbody=f'''<div class="container local-page"><nav class="breadcrumbs" aria-label="Ruta de navegación"><a href="/">Inicio</a> / <a href="/#projects">Proyectos</a> / <span aria-current="page">{name}</span></nav><p class="eyebrow">PROYECTOS REALES · TODO EUSKADI</p><h1>{"Instalaciones fotovoltaicas" if slug=="eskoriatza" else "Instalación fotovoltaica"}<br>en {name}</h1><p class="lead">{subtitle}</p><div class="project-facts"><span><strong>10 kWp</strong> Fotovoltaica{" por instalación" if slug=="eskoriatza" else ""}</span><span><strong>48 kWh</strong> Baterías{" por instalación" if slug=="eskoriatza" else ""}</span><span>{"Sistema trifásico" if slug=="ermua" else "Dos instalaciones" if slug=="eskoriatza" else "Con respaldo ante apagones"}</span></div><p class="project-description">{description}</p>{images}<section class="local-cta pale"><p class="eyebrow">TU PRÓXIMO PROYECTO</p><h2>¿Estás en {name} o alrededores?</h2><p>Instalamos en todo Euskadi. Consulta nuestra propuesta de fotovoltaica y baterías para 2027 y la tramitación gratuita de ayudas Eguzki Hotz para nuestras instalaciones, sin compromiso de instalar.</p><div class="actions"><a class="btn" href="{WA}">Consultar mi instalación ↗</a><a class="text-link" href="/#process">Conocer el proceso</a></div><p class="fine">Ayudas sujetas a elegibilidad y resolución. Backup con conmutador; autonomía según carga, potencia y configuración.</p></section><nav aria-label="Otros proyectos"><h2>Más proyectos en Euskadi</h2><div class="local-links">{''.join(f'<a href="/proyectos/{s}/">{n} ↗</a>' for s,n,*_ in locations if s!=slug)}</div></nav></div>'''
 target=ROOT/'proyectos'/slug/'index.html';target.parent.mkdir(parents=True,exist_ok=True)
 target.write_text(shell(f'Placas solares en {name}: 10 kWp y 48 kWh | Foralum Solar',f'Proyecto real de Foralum Solar en {name}: fotovoltaica de 10 kWp y baterías de 48 kWh. Fotografías propias'+(' y sistema trifásico.' if slug=='ermua' else '. Instalaciones en todo Euskadi.'),f'/proyectos/{slug}/',localbody,items[-1]['image'],crumbs=[('Inicio','/'),('Proyectos','/#projects'),(name,f'/proyectos/{slug}/')]))
urls=['/']+[f'/proyectos/{s}/' for s,*_ in locations]
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{DOMAIN}{path}</loc></url>\n' for path in urls)+'</urlset>\n')
(ROOT/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
print('Built homepage, 6 local project pages and sitemap.')
