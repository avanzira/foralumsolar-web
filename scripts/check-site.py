#!/usr/bin/env python3
"""Check all canonical HTML pages, local references and manifest invariants offline."""
from __future__ import annotations

import argparse
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
from site_data import load_projects, project_photos, address_text


def require(condition: object, message: str) -> None:
    if not condition:
        raise ValueError(message)


class Page(HTMLParser):
    def __init__(self, path: Path) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.links: list[str] = []
        self.images: list[dict[str, str]] = []
        self.h1 = 0
        self.lang = ''
        self.metadata: dict[str, str] = {}
        self.canonical = ''
        self.text: list[str] = []
        self.title: list[str] = []
        self.structured: list[dict] = []
        self._tag = ''
        self._json: list[str] | None = None
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {key: value or '' for key, value in attrs}
        self._tag = tag
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'html':
            self.lang = a.get('lang', '')
        if tag == 'h1':
            self.h1 += 1
        if tag == 'meta':
            self.metadata[a.get('name', a.get('property', ''))] = a.get('content', '')
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonical = a.get('href', '')
        if tag == 'img' and a.get('src'):
            self.images.append(a)
        if tag == 'script' and a.get('type') == 'application/ld+json':
            self._json = []
        self.links.extend(a[key] for key in ('href', 'src', 'action') if key in a)

    def handle_data(self, data: str) -> None:
        if self._json is not None:
            self._json.append(data)
        elif self._tag not in {'script', 'style'}:
            self.text.append(data)
        if self._tag == 'title':
            self.title.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == 'script' and self._json is not None:
            self.structured.append(json.loads(''.join(self._json)))
            self._json = None
        self._tag = ''


def check(root: Path) -> int:
    company = json.loads((root / 'assets/config/es.company.json').read_text(encoding='utf-8'))
    domain = company['computed']['canonical_url'].rstrip('/')
    site = urlsplit(domain)
    sitemap = [node.text for node in ET.parse(root / 'sitemap.xml').findall('{*}url/{*}loc')]
    require(len(sitemap) == len(set(sitemap)), 'Duplicate sitemap URLs')
    require(domain + '/' in sitemap, 'Homepage missing from sitemap')
    excluded = {'assets', 'docs', 'tests', 'node_modules', 'output'}
    files = [path for path in root.rglob('*.html') if path.name != '404.html' and not any(part.startswith('.') or part in excluded for part in path.relative_to(root).parts)]
    pages = {path.resolve(): Page(path) for path in files}
    canonicals: set[str] = set()
    titles: set[str] = set()
    descriptions: set[str] = set()
    for path, page in pages.items():
        title = ''.join(page.title).strip()
        description = page.metadata.get('description', '').strip()
        require(page.h1 == 1 and page.lang == 'es', f'Invalid headings/language: {path}')
        require(title and title not in titles, f'Empty/duplicate title: {path}')
        require(description and description not in descriptions, f'Empty/duplicate description: {path}')
        titles.add(title)
        descriptions.add(description)
        expected = domain + '/' + path.relative_to(root).as_posix().removesuffix('index.html')
        require(page.canonical == expected, f'Incorrect canonical: {path}')
        require(page.canonical not in canonicals, f'Duplicate canonical: {path}')
        canonicals.add(page.canonical)
        require(len(page.ids) == len(set(page.ids)), f'Duplicate IDs: {path}')
        require(page.metadata.get('og:title') == title and page.metadata.get('og:description') == description, f'Inconsistent Open Graph: {path}')
        require(page.metadata.get('og:url') == expected, f'Incorrect Open Graph URL: {path}')
        require(page.structured, f'Missing JSON-LD: {path}')
        graph = [entity for doc in page.structured for entity in doc.get('@graph', [])]
        business = next((entity for entity in graph if entity.get('@type') == 'LocalBusiness'), None)
        require(business is not None, f'Missing business entity: {path}')
        require(business['name'] == company['brand']['name'] and business['email'] == company['contact_info']['email'], f'Inconsistent business contact: {path}')
        require(business['telephone'] == '+' + ''.join(c for c in company['contact_info']['phone'] if c.isdigit()), f'Inconsistent business phone: {path}')
        require(business['areaServed']['name'] == company['area_served'], f'Inconsistent area: {path}')
        require(business['address'] == {'@type': 'PostalAddress', **company['locations'][0]['address']}, f'Inconsistent address: {path}')
        webpage = next((entity for entity in graph if entity.get('@type') == 'WebPage'), {})
        require(webpage.get('url') == expected and webpage.get('name') == title and webpage.get('description') == description and webpage.get('inLanguage') == page.lang, f'Inconsistent page entity: {path}')
        for image in page.images:
            require(image.get('alt', '').strip() and int(image.get('width', '0')) > 0 and int(image.get('height', '0')) > 0, f'Invalid image attributes: {path}')
        for raw in page.links + [page.metadata['og:image']]:
            url = urlsplit(raw)
            if url.scheme or url.netloc:
                require(url.scheme in {'http', 'https', 'mailto', 'tel'} and bool(url.path or url.netloc), f'Invalid URL: {raw}')
                if url.scheme in {'http', 'https'}:
                    require(bool(url.hostname), f'Missing URL host: {raw}')
                if url.netloc != site.netloc:
                    continue  # Offline syntax check, not a claim that remote services are reachable.
            target = (root / unquote(url.path).lstrip('/')) if url.path.startswith('/') else path.parent / unquote(url.path)
            target = target.resolve()
            target.relative_to(root)
            if target.is_dir():
                target /= 'index.html'
            require(target.exists(), f'Missing target {raw} from {path}')
            if url.fragment and target.suffix == '.html':
                dest = pages.get(target) or Page(target)
                require(url.fragment in dest.ids, f'Missing fragment {raw} from {path}')
    require(set(sitemap) == canonicals, 'Sitemap and canonical pages differ')
    manifest = json.loads((root / 'assets/config/image-manifest.json').read_text(encoding='utf-8'))
    for field in ('source', 'image'):
        values = [item[field] for item in manifest]
        require(len(values) == len(set(values)), f'Duplicate manifest {field}')
    for item in manifest:
        target = (root / item['image']).resolve()
        target.relative_to(root / 'assets/img/projects/residencial')
        require(target.is_file() and target.suffix == '.webp', f'Missing WebP: {target}')
        require(item['width'] > 0 and item['height'] > 0 and max(item['width'], item['height']) <= 1600, f'Invalid photo dimensions: {target}')
        require(not (root / item['source']).exists(), f'Original not cleaned up: {item["source"]}')
    for project in load_projects(root):
        require((root / 'proyectos' / project.slug / 'index.html').resolve() in pages, f'Missing project: {project.slug}')
        items = project_photos(manifest, project)
        require(items and project.cover in {item['image'] for item in items}, f'Missing project photos/cover: {project.slug}')
        require(set(project.groups) == {item['group'] for item in items}, f'Missing/unknown installation groups: {project.slug}')
    home_text = ' '.join(pages[(root / 'index.html').resolve()].text)
    for value in [company['contact_info']['phone'], company['contact_info']['email'], *[address_text(location['address']) for location in company['locations']]]:
        require(value in home_text, f'Configured contact absent from visible content: {value}')
    print(f'PASS: {len(pages)} pages, {len(manifest)} photographs, links, metadata, structured data and sitemap.')
    return len(pages)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    check(parser.parse_args().root.resolve())
