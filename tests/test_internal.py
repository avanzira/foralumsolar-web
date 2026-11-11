"""Regression tests use temporary sites; never modify production photos or send requests."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))


def module(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / file)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


checker = module('check_site', 'check-site.py')
try:
    optimizer = module('optimize_images', 'optimize-images.py')
except ModuleNotFoundError as error:
    if error.name != 'PIL':
        raise
    optimizer = None


class SiteTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        shutil.copytree(ROOT / 'assets/config', self.root / 'assets/config')
        # Checks are structural; decoding is covered separately by ImageTests.
        for image in (ROOT / 'assets/img').rglob('*.webp'):
            target = self.root / image.relative_to(ROOT)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b'structural-fixture')
        for name in ('assets/css/site.css', 'assets/js/site.js'):
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text('/* fixture */', encoding='utf-8')

    def read(self, name: str):
        return json.loads((self.root / 'assets/config' / name).read_text(encoding='utf-8'))

    def save(self, name: str, data: object) -> None:
        (self.root / 'assets/config' / name).write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')

    def build(self) -> None:
        subprocess.run([sys.executable, str(ROOT / 'scripts/build-site.py'), '--root', str(self.root)], check=True, capture_output=True, text=True)

    def test_current_build_and_idempotence(self) -> None:
        self.build()
        first = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob('*.html')}
        self.build()
        self.assertEqual(first, {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob('*.html')})
        self.assertEqual(checker.check(self.root), 1 + len(self.read('es.local-projects.json')))

    def test_configuration_changes_reach_html_schema_and_sitemap(self) -> None:
        company = self.read('es.company.json')
        company['computed']['canonical_url'] = 'https://example.test/'
        company['contact_info'].update(phone='+34 600 000 000', email='hello@example.test', whatsapp_text='Hola & más')
        company['locations'][0]['address']['streetAddress'] = 'Calle de prueba 5'
        company['proposal'].update(pv_kwp=12, battery_kwh=60)
        company['installation_year'] = 2028
        company['workflow'][0]['title'] = 'Nuevo primer paso'
        self.save('es.company.json', company)
        self.build()
        checker.check(self.root)
        home = (self.root / 'index.html').read_text()
        for text in ('https://example.test/', 'hello@example.test', 'Calle de prueba 5', '12 <small>kWp', '60 <small>kWh', '2028', 'Nuevo primer paso', 'Hola%20%26%20m%C3%A1s'):
            self.assertIn(text, home)
        self.assertNotIn('tel:+34623191321', home)
        self.assertNotIn('mailto:ventas@foralumsolar.es', home)
        self.assertIn('https://example.test/proyectos/ermua/', (self.root / 'sitemap.xml').read_text())

    def test_extra_project_and_photo_need_no_counter_edits(self) -> None:
        projects = self.read('es.local-projects.json')
        project = dict(projects[0], slug='tolosa', name='Tolosa', folder='Tolosa', groups=[3], pv_kwp=12, battery_kwh=60)
        project['cover'] = 'assets/img/projects/residencial/Tolosa/tolosa.webp'
        projects.append(project)
        self.save('es.local-projects.json', projects)
        manifest = self.read('image-manifest.json')
        manifest.append(dict(source='assets/img/projects/residencial/Tolosa/new.jpg', image=project['cover'], width=1000, height=800, group=3))
        self.save('image-manifest.json', manifest)
        target = self.root / project['cover']
        target.parent.mkdir(parents=True)
        target.write_bytes(b'fixture')
        self.build()
        self.assertEqual(checker.check(self.root), 1 + len(projects))
        page = (self.root / 'proyectos/tolosa/index.html').read_text()
        self.assertIn('12 kWp', page)
        self.assertIn('60 kWh', page)

    def test_campaign_markup_and_metadata_on_generated_pages(self) -> None:
        self.build()
        for path in [self.root / 'index.html', *(self.root / 'proyectos').rglob('index.html')]:
            html = path.read_text()
            page = checker.Page(path)
            self.assertIn('<strong class="aid-highlight">Eguzki Hotz</strong>', html)
            self.assertNotIn('<strong', ''.join(page.title))
            self.assertIn('Eguzki Hotz', page.metadata['description'])
            self.assertEqual(page.metadata['twitter:title'], ''.join(page.title))
            self.assertEqual(page.metadata['twitter:description'], page.metadata['description'])
            graph = page.structured[0]['@graph']
            webpage = next(entity for entity in graph if entity['@type'] == 'WebPage')
            self.assertEqual(webpage['mentions']['name'], 'Eguzki Hotz')
        self.assertIn('Dudas sobre', (self.root / 'index.html').read_text())

    def test_unknown_content_reference_stops_build(self) -> None:
        company = self.read('es.company.json')
        company['hero']['lead'] = '{{missing.value}}'
        self.save('es.company.json', company)
        with self.assertRaises(subprocess.CalledProcessError):
            self.build()

    def test_broken_link_and_duplicate_sitemap_are_rejected(self) -> None:
        self.build()
        home = self.root / 'index.html'
        original = home.read_text()
        home.write_text(original.replace('href="#process"', 'href="#does-not-exist"'))
        with self.assertRaisesRegex(ValueError, 'Missing fragment'):
            checker.check(self.root)
        home.write_text(original)
        sitemap = self.root / 'sitemap.xml'
        text = sitemap.read_text()
        sitemap.write_text(text.replace('</urlset>', '<url><loc>https://foralumsolar.es/</loc></url></urlset>'))
        with self.assertRaisesRegex(ValueError, 'Duplicate sitemap'):
            checker.check(self.root)

    def test_empty_title_and_wrong_schema_contact_are_rejected(self) -> None:
        self.build()
        home = self.root / 'index.html'
        original = home.read_text()
        import re
        home.write_text(re.sub(r'<title>.*?</title>', '<title> </title>', original))
        with self.assertRaisesRegex(ValueError, 'title'):
            checker.check(self.root)
        home.write_text(original.replace('"email": "ventas@foralumsolar.es"', '"email": "wrong@example.test"'))
        with self.assertRaisesRegex(ValueError, 'business contact'):
            checker.check(self.root)

    def test_html_and_jsonld_escape_content(self) -> None:
        company = self.read('es.company.json')
        company['brand']['name'] = 'Test </script><script>alert(1)</script> & marca'
        self.save('es.company.json', company)
        self.build()
        checker.check(self.root)
        html = (self.root / 'index.html').read_text()
        self.assertNotIn('<script>alert(1)</script>', html)
        self.assertIn('&lt;/script&gt;', html)


class CampaignTests(unittest.TestCase):
    def test_emphasis_only_changes_visible_text(self) -> None:
        from content_markup import highlight_campaign
        source = '<a href="/?q=Eguzki Hotz" aria-label="Eguzki Hotz">Eguzki Hotz &amp; fotovoltaica</a><script>{"name":"Eguzki Hotz"}</script><textarea>Eguzki Hotz</textarea>'
        result = highlight_campaign(source, 'Eguzki Hotz')
        self.assertIn('href="/?q=Eguzki Hotz"', result)
        self.assertIn('aria-label="Eguzki Hotz"', result)
        self.assertIn('<strong class="aid-highlight">Eguzki Hotz</strong> &amp; fotovoltaica', result)
        self.assertIn('<script>{"name":"Eguzki Hotz"}</script>', result)
        self.assertIn('<textarea>Eguzki Hotz</textarea>', result)
        self.assertEqual(result.count('class="aid-highlight"'), 1)
        self.assertEqual(highlight_campaign(result, 'Eguzki Hotz'), result)

    def test_uppercase_and_existing_strong(self) -> None:
        from content_markup import highlight_campaign
        result = highlight_campaign('<h2>EGUZKI HOTZ</h2><strong>Eguzki Hotz</strong>', 'Eguzki Hotz')
        self.assertEqual(result, '<h2><strong class="aid-highlight">EGUZKI HOTZ</strong></h2><strong>Eguzki Hotz</strong>')


@unittest.skipIf(optimizer is None, 'Pillow not installed; run the image suite with the documented tools environment')
class ImageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        config = self.root / 'assets/config'
        config.mkdir(parents=True)
        self.folder = self.root / 'assets/img/projects/residencial/Test'
        self.folder.mkdir(parents=True)
        self.manifest = config / 'image-manifest.json'
        self.manifest.write_text('[]')
        project = dict(slug='test', name='Test', folder='Test', subtitle='Fixture', description='Fixture', pv_kwp=10, battery_kwh=48, groups=[1], phase=None, cover='unused.webp')
        (config / 'es.local-projects.json').write_text(json.dumps([project]))

    def photo(self, name: str, color: str = 'blue') -> Path:
        from PIL import Image
        source = self.folder / name
        Image.new('RGB', (1800, 900), color).save(source)
        return source

    def test_incremental_import_noop_and_manifest_preservation(self) -> None:
        first = self.photo('first.jpg')
        self.assertEqual(optimizer.import_photos(self.root), 1)
        self.assertFalse(first.exists())
        original = json.loads(self.manifest.read_text())
        self.assertEqual(optimizer.import_photos(self.root), 0)
        second = self.photo('second.jpg', 'red')
        self.assertEqual(optimizer.import_photos(self.root), 1)
        result = json.loads(self.manifest.read_text())
        self.assertEqual(result[:len(original)], original)
        self.assertEqual(len(result), len(original) + 1)
        self.assertFalse(second.exists())
        for item in result:
            self.assertEqual(optimizer.verify_image(self.root / item['image']), (1600, 800))

    def test_conversion_failure_preserves_originals_and_resumes(self) -> None:
        first, second = self.photo('a.jpg'), self.photo('b.jpg', 'red')
        original_manifest = self.manifest.read_bytes()
        calls = 0
        def fail_second(source: Path, target: Path) -> tuple[int, int]:
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError('Simulated conversion failure')
            return optimizer.convert(source, target)
        with self.assertRaises(OSError):
            optimizer.import_photos(self.root, fail_second)
        self.assertTrue(first.exists() and second.exists())
        self.assertEqual(self.manifest.read_bytes(), original_manifest)
        self.assertEqual(optimizer.import_photos(self.root), 2)
        self.assertFalse(first.exists() or second.exists())
        self.assertEqual(optimizer.import_photos(self.root), 0)

    def test_manifest_write_failure_and_cleanup_failure_resume(self) -> None:
        source = self.photo('a.jpg')
        real_save = optimizer.save_json
        def fail_manifest(path: Path, value: object) -> None:
            if path == self.manifest:
                raise OSError('Simulated manifest failure')
            real_save(path, value)
        with patch.object(optimizer, 'save_json', side_effect=fail_manifest):
            with self.assertRaises(OSError):
                optimizer.import_photos(self.root)
        self.assertTrue(source.exists())
        real_unlink = Path.unlink
        def fail_source(path: Path, *args, **kwargs) -> None:
            if path == source:
                raise OSError('Simulated cleanup failure')
            real_unlink(path, *args, **kwargs)
        with patch.object(Path, 'unlink', fail_source):
            with self.assertRaises(OSError):
                optimizer.import_photos(self.root)
        self.assertTrue(source.exists())
        self.assertEqual(optimizer.import_photos(self.root), 1)
        self.assertFalse(source.exists())
        self.assertEqual(len(json.loads(self.manifest.read_text())), 1)

    def test_corrupt_file_never_deletes_originals(self) -> None:
        first = self.photo('a.jpg')
        corrupt = self.folder / 'bad.jpg'
        corrupt.write_bytes(b'not-an-image')
        with self.assertRaises(OSError):
            optimizer.import_photos(self.root)
        self.assertTrue(first.exists() and corrupt.exists())
        self.assertEqual(json.loads(self.manifest.read_text()), [])

    def test_existing_destination_is_not_overwritten(self) -> None:
        self.photo('a.jpg')
        optimizer.import_photos(self.root)
        registered = json.loads(self.manifest.read_text())
        target = self.root / registered[0]['image']
        previous = target.read_bytes()
        duplicate = self.photo('same-photo-new-name.jpg')
        with self.assertRaises(FileExistsError):
            optimizer.import_photos(self.root)
        self.assertTrue(duplicate.exists())
        self.assertEqual(target.read_bytes(), previous)
        self.assertEqual(json.loads(self.manifest.read_text()), registered)

    def test_unknown_installation_prefix_preserves_original(self) -> None:
        path = self.root / 'assets/config/es.local-projects.json'
        projects = json.loads(path.read_text())
        projects[0].update(groups=[1, 2], source_group_prefixes={'A-': 1, 'B-': 2})
        path.write_text(json.dumps(projects))
        source = self.photo('unknown.jpg')
        with self.assertRaisesRegex(ValueError, 'Unknown installation group'):
            optimizer.import_photos(self.root)
        self.assertTrue(source.exists())
        self.assertEqual(json.loads(self.manifest.read_text()), [])

    def test_modified_source_after_failure_is_not_deleted(self) -> None:
        source = self.photo('a.jpg')
        with self.assertRaises(OSError):
            optimizer.import_photos(self.root, lambda *_: (_ for _ in ()).throw(OSError('failure')))
        source.write_bytes(b'changed-original')
        with self.assertRaisesRegex(ValueError, 'Source changed'):
            optimizer.import_photos(self.root)
        self.assertTrue(source.exists())


if __name__ == '__main__':
    unittest.main()
