"""Нормализация и работа с тегами пет-проектов.

Функции:
- normalize_tag(tag) — trim + lower + схлопывание пробелов, пустой → ValueError;
- normalize_tags(tags) — нормализация списка с удалением дубликатов;
- filter_by_tag(projects, tag) — проекты, содержащие тег (после нормализации);
- unique_tags(projects) — все уникальные теги в каталоге, отсортированные.
"""

from __future__ import annotations

import unicodedata
from typing import Iterable


def normalize_tag(tag: str) -> str:
    """Привести тег к каноническому виду.

    - Unicode NFKC-нормализация (например, полноширинные символы → обычные);
    - trim по краям;
    - схлопывание внутренних пробелов в один;
    - lower;
    - пустой результат → ValueError.
    """
    if not isinstance(tag, str):
        raise ValueError("tag must be a string")

    normalized = unicodedata.normalize("NFKC", tag)
    normalized = " ".join(normalized.split()).lower()

    if not normalized:
        raise ValueError("tag must not be empty")

    return normalized


def normalize_tags(tags: Iterable[str]) -> list[str]:
    """Нормализовать список тегов и убрать дубликаты, сохранив порядок."""
    seen: set[str] = set()
    result: list[str] = []
    for raw in tags:
        tag = normalize_tag(raw)
        if tag not in seen:
            seen.add(tag)
            result.append(tag)
    return result


def filter_by_tag(projects: list[dict], tag: str) -> list[dict]:
    """Вернуть проекты, у которых есть заданный тег (с нормализацией)."""
    target = normalize_tag(tag)
    result: list[dict] = []
    for project in projects:
        project_tags = {normalize_tag(t) for t in project.get("tags", [])}
        if target in project_tags:
            result.append(project)
    return result


def unique_tags(projects: list[dict]) -> list[str]:
    """Все уникальные нормализованные теги каталога, отсортированные."""
    tags: set[str] = set()
    for project in projects:
        for raw in project.get("tags", []):
            tags.add(normalize_tag(raw))
    return sorted(tags)