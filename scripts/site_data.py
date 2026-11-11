"""Shared content models and configuration helpers for build, checks and photo imports."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TypedDict
import json


class Photo(TypedDict):
    source: str
    image: str
    width: int
    height: int
    group: int


@dataclass(frozen=True)
class Project:
    slug: str
    name: str
    folder: str
    subtitle: str
    description: str
    pv_kwp: float
    battery_kwh: float
    groups: list[int]
    phase: str | None
    cover: str
    source_group_prefixes: dict[str, int] | None = None


def read_json(root: Path, name: str) -> object:
    return json.loads((root / 'assets/config' / name).read_text(encoding='utf-8'))


def load_projects(root: Path) -> list[Project]:
    projects = [Project(**resolve_tokens(item, item)) for item in read_json(root, 'es.local-projects.json')]
    slugs = [project.slug for project in projects]
    if len(slugs) != len(set(slugs)):
        raise ValueError('Project slugs must be unique')
    for project in projects:
        if not project.slug or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-' for c in project.slug):
            raise ValueError(f'Unsafe project slug: {project.slug}')
        if Path(project.folder).name != project.folder or project.folder in {'.', '..'}:
            raise ValueError(f'Unsafe project folder: {project.folder}')
        if not project.groups or len(set(project.groups)) != len(project.groups):
            raise ValueError(f'Invalid groups: {project.slug}')
        if project.pv_kwp <= 0 or project.battery_kwh <= 0 or any(group <= 0 for group in project.groups):
            raise ValueError(f'Invalid project capacities/groups: {project.slug}')
        if project.source_group_prefixes and (not all(project.source_group_prefixes) or not set(project.source_group_prefixes.values()) <= set(project.groups)):
            raise ValueError(f'Invalid source group prefixes: {project.slug}')
    return projects


def project_photos(photos: list[Photo], project: Project) -> list[Photo]:
    folder = Path('assets/img/projects/residencial') / project.folder
    return [photo for photo in photos if Path(photo['image']).parent == folder]


def address_text(address: dict[str, str]) -> str:
    text = f"{address['streetAddress']}, {address['postalCode']} {address['addressLocality']}"
    region = address.get('addressRegion')
    return f'{text} ({region})' if region else text


def format_capacity(value: float) -> str:
    return f'{value:g}'


def resolve_tokens(value: object, context: dict[str, object]) -> object:
    """Resolve explicit {{path.to.value}} references; unknown values fail the build."""
    import re
    if isinstance(value, str):
        def replace(match: re.Match[str]) -> str:
            current: object = context
            for key in match.group(1).split('.'):
                if not isinstance(current, dict) or key not in current:
                    raise ValueError(f'Unknown content reference: {match.group(1)}')
                current = current[key]
            if isinstance(current, (dict, list)):
                raise ValueError(f'Content reference is not scalar: {match.group(1)}')
            return str(current)
        return re.sub(r'\{\{\s*([A-Za-z0-9_.]+)\s*\}\}', replace, value)
    if isinstance(value, list):
        return [resolve_tokens(item, context) for item in value]
    if isinstance(value, dict):
        return {key: resolve_tokens(item, context) for key, item in value.items()}
    return value
