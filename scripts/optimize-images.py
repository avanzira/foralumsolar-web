#!/usr/bin/env python3
"""Incremental WebP import with a recoverable journal. Requires Pillow."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from typing import Callable
from PIL import Image, ImageOps
from site_data import Photo, load_projects

SOURCE_EXTENSIONS = {'.jpg', '.jpeg', '.png'}


def save_json(path: Path, value: object) -> None:
    """Atomic replace: readers see either the previous or the complete next file."""
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    os.replace(temporary, path)


def safe_path(root: Path, relative: str) -> Path:
    path = (root / relative).resolve()
    path.relative_to((root / 'assets/img').resolve())
    return path


def verify_image(path: Path, expected: tuple[int, int] | None = None) -> tuple[int, int]:
    with Image.open(path) as image:
        image.load()
        if image.format != 'WEBP' or image.getexif() or image.info.get('icc_profile'):
            raise ValueError(f'Invalid or metadata-bearing WebP: {path}')
        if expected is not None and image.size != expected:
            raise ValueError(f'Unexpected dimensions: {path}')
        return image.size


def convert(source: Path, target: Path) -> tuple[int, int]:
    temporary = target.with_suffix('.webp.tmp')
    with Image.open(source) as original:
        image = ImageOps.exif_transpose(original).convert('RGB')
        image.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
        # Recreate pixels to avoid copying metadata from the original image's info.
        clean = Image.new('RGB', image.size)
        clean.paste(image)
        clean.save(temporary, 'WEBP', quality=83, method=6)
    dimensions = verify_image(temporary, image.size)
    if target.exists():
        raise FileExistsError(f'Refusing to overwrite {target}')
    os.replace(temporary, target)
    return dimensions


def digest_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def import_photos(root: Path, converter: Callable[[Path, Path], tuple[int, int]] = convert) -> int:
    config = root / 'assets/config'
    manifest_path = config / 'image-manifest.json'
    journal_path = config / '.image-import.json'
    manifest: list[Photo] = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else []
    pending = json.loads(journal_path.read_text(encoding='utf-8')) if journal_path.exists() else []
    if not pending:
        known_sources = {item['source'] for item in manifest}
        known_images = {item['image'] for item in manifest}
        for project in load_projects(root):
            folder = root / 'assets/img/projects/residencial' / project.folder
            for source in sorted(folder.iterdir()):
                if source.suffix.lower() not in SOURCE_EXTENSIONS or not source.is_file():
                    continue
                relative = source.relative_to(root).as_posix()
                if relative in known_sources:
                    raise ValueError(f'Source already registered; do not replace silently: {relative}')
                # New photos in multi-installation folders must identify their group explicitly.
                group = project.groups[0]
                if len(project.groups) > 1:
                    prefixes = project.source_group_prefixes or {}
                    matched = next((value for prefix, value in sorted(prefixes.items(), key=lambda pair: -len(pair[0])) if source.stem.startswith(prefix)), None)
                    if matched not in project.groups:
                        raise ValueError(f'Unknown installation group: {relative}')
                    group = matched
                fingerprint = digest_file(source)
                group_name = f'-instalacion-{group}' if len(project.groups) > 1 else ''
                target = folder / f'{project.slug}{group_name}-fotovoltaica-{fingerprint[:12]}.webp'
                if target.exists() or target.relative_to(root).as_posix() in known_images:
                    raise FileExistsError(f'Existing destination (possibly duplicate photograph): {target}')
                pending.append({'source': relative, 'image': target.relative_to(root).as_posix(), 'group': group, 'sha256': fingerprint})
        if not pending:
            return 0
        # Persist the plan BEFORE creating files. Successful partial work can be resumed.
        save_json(journal_path, pending)

    additions: list[Photo] = []
    for item in pending:
        source = safe_path(root, item['source'])
        target = safe_path(root, item['image'])
        if source.exists() and digest_file(source) != item['sha256']:
            raise ValueError(f'Source changed during import: {source}')
        if not target.exists():
            width, height = converter(source, target)
        else:
            width, height = verify_image(target)
        additions.append({'source': item['source'], 'image': item['image'], 'width': width, 'height': height, 'group': item['group']})

    # ALL targets must decode before updating the manifest or deleting ANY original.
    by_image = {item['image']: item for item in manifest}
    for item in additions:
        existing = by_image.get(item['image'])
        if existing is not None and existing != item:
            raise ValueError(f'Manifest conflict: {item["image"]}')
        by_image[item['image']] = item
    save_json(manifest_path, list(by_image.values()))
    # A restart after a deletion failure re-verifies targets and completes cleanup.
    for item in pending:
        source = safe_path(root, item['source'])
        if source.exists():
            if digest_file(source) != item['sha256']:
                raise ValueError(f'Source changed before cleanup: {source}')
            source.unlink()
    journal_path.unlink()
    return len(additions)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    count = import_photos(args.root.resolve())
    print(f'Imported and verified {count} photographs; existing manifest entries preserved.')


if __name__ == '__main__':
    main()
