#!/usr/bin/env python3
"""Dependency-free checks for generated HTML, local links, metadata and content."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):
  super().__init__(); self.ids=[]; self.links=[];self.images=[];self.h1=0;self.lang=None;self.title=False;self.description=False;self.canonical=None;self.ld=False;self.structured=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='html':self.lang=a.get('lang')
  if tag=='title':self.title=True
  if tag=='h1':self.h1+=1
  if tag=='meta' and a.get('name')=='description':self.description=bool(a.get('content'))
  if tag=='link' and a.get('rel')=='canonical':self.canonical=a.get('href')
  if tag=='img' and a.get('src'):self.images.append(a)
  if tag=='script' and a.get('type')=='application/ld+json':self.ld=True
  for key in ('href','src','action'):
   if key in a:self.links.append(a[key])
 def handle_data(self,data):
  if self.ld:self.structured.append(json.loads(data))
 def handle_endtag(self,tag):
  if tag=='script':self.ld=False
pages=[ROOT/'index.html',*sorted((ROOT/'proyectos').glob('*/index.html'))]
assert len(pages)==7
parsed={}
for path in pages:
 p=Page();p.feed(path.read_text());parsed[path]=p
 assert p.h1==1 and p.lang=='es' and p.title and p.description and p.canonical and p.structured,path
 assert len(p.ids)==len(set(p.ids)),path
 for im in p.images:
  assert im.get('alt') is not None and im.get('width') and im.get('height'),(path,im)
for path,p in parsed.items():
 for raw in p.links:
  u=urlsplit(raw)
  if u.scheme or u.netloc:continue
  target=(ROOT / unquote(u.path).lstrip('/')) if u.path.startswith('/') else (path.parent / unquote(u.path))
  if target.is_dir():target=target/'index.html'
  assert target.exists(),(path,raw)
  if u.fragment and target.suffix=='.html':
   dest=parsed.get(target)
   if dest is None:dest=Page();dest.feed(target.read_text())
   assert u.fragment in dest.ids,(path,raw)
urls=ET.parse(ROOT/'sitemap.xml').findall('{*}url/{*}loc')
assert len(urls)==7
assert len({p.canonical for p in parsed.values()})==7
assert {u.text for u in urls}=={p.canonical for p in parsed.values()}
for path in pages:
 text=path.read_text()
 assert 'Euskadi y Cuenca' not in text
 assert 'climatización' not in text
 assert 'conmutador' in text
manifest=json.loads((ROOT/'assets/config/image-manifest.json').read_text())
assert len(manifest)==38
assert not list((ROOT/'assets/img/projects/residencial').glob('*/*.jp*g'))
assert len([p for p in manifest if p['group']==2])==4
print('PASS: 7 static pages, links and fragments, metadata, structured data, images, coverage and sitemap.')
