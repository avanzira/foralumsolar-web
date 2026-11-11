#!/usr/bin/env python3
"""Deterministic, verified WebP conversion. Requires Pillow; run before build-site.py."""
from pathlib import Path
import json
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
base = ROOT / 'assets/img/projects/residencial'
manifest = []
for folder in sorted(p for p in base.iterdir() if p.is_dir()):
    slug = 'maruri-jatabe' if folder.name == 'Maruri' else folder.name.lower()
    sources = sorted(p for p in folder.iterdir() if p.suffix.lower() in {'.jpg', '.jpeg', '.png'})
    for index, source in enumerate(sources, 1):
        group = ('-instalacion-2' if source.stem.startswith('16W') else '-instalacion-1') if slug == 'eskoriatza' else ''
        name = f'{slug}{group}-fotovoltaica-{index:02d}.webp'
        target = folder / name
        if target.exists():
            raise RuntimeError(f'Refusing to overwrite {target}')
        with Image.open(source) as original:
            im = ImageOps.exif_transpose(original).convert('RGB')
            im.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
            im.save(target, 'WEBP', quality=83, method=6)
        with Image.open(target) as check:
            check.load()
            assert check.format == 'WEBP' and check.size == im.size
            assert not check.getexif()
        manifest.append({'source': str(source.relative_to(ROOT)), 'image': str(target.relative_to(ROOT)), 'width': im.width, 'height': im.height, 'group': 2 if source.stem.startswith('16W') else 1})
# Delete only after ALL photographs have converted and decoded successfully.
if manifest:
    (ROOT / 'assets/config/image-manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n')
    for item in manifest:
        (ROOT / item['source']).unlink()
    print(f'Converted and verified {len(manifest)} photographs; originals removed.')
else:
    print('No source photographs to convert; existing manifest preserved.')
# The supplied logo is a complete contact card. Crop only its brand portion.
source = ROOT / 'assets/img/fliers/logo_tema_color_azul_claro.png'
with Image.open(source) as original:
    im = original.convert('RGB')
    w, h = im.size
    brand = im.crop((int(w*.035), int(h*.06), int(w*.965), int(h*.61)))
    brand.thumbnail((1000, 420), Image.Resampling.LANCZOS)
    brand.save(ROOT / 'assets/img/brand/foralum-azul.webp', 'WEBP', quality=90, method=6)
