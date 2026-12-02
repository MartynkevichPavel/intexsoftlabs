import pytest

from app.tags import normalize_tag, normalize_tags, filter_by_tag, unique_tags


# --- normalize_tag ---

def test_normalize_tag_basic():
    assert normalize_tag("Python") == "python"


def test_normalize_tag_trims_spaces():
    assert normalize_tag("  FastAPI  ") == "fastapi"


def test_normalize_tag_collapses_inner_spaces():
    assert normalize_tag("machine   learning") == "machine learning"


def test_normalize_tag_unicode_nfkc():
    # Полноширинные символы → обычные
    assert normalize_tag("Ｐｙｔｈｏｎ") == "python"


def test_normalize_tag_empty_raises():
    with pytest.raises(ValueError):
        normalize_tag("   ")


def test_normalize_tag_non_string_raises():
    with pytest.raises(ValueError):
        normalize_tag(123)  # type: ignore[arg-type]


# --- normalize_tags ---

def test_normalize_tags_dedup_preserves_order():
    result = normalize_tags(["Python", "python", "FastAPI", "fastapi", "  React "])
    assert result == ["python", "fastapi", "react"]


def test_normalize_tags_empty_list():
    assert normalize_tags([]) == []


def test_normalize_tags_invalid_item_raises():
    with pytest.raises(ValueError):
        normalize_tags(["ok", "   "])


# --- filter_by_tag ---

def _projects():
    return [
        {"title": "A", "tags": ["Python", "FastAPI"]},
        {"title": "B", "tags": ["python"]},
        {"title": "C", "tags": ["React"]},
        {"title": "D", "tags": []},
    ]


def test_filter_by_tag_case_insensitive():
    result = filter_by_tag(_projects(), "PYTHON")
    titles = [p["title"] for p in result]
    assert titles == ["A", "B"]


def test_filter_by_tag_no_match():
    assert filter_by_tag(_projects(), "golang") == []


def test_filter_by_tag_empty_tag_raises():
    with pytest.raises(ValueError):
        filter_by_tag(_projects(), "   ")


# --- unique_tags ---

def test_unique_tags_sorted_and_normalized():
    assert unique_tags(_projects()) == ["fastapi", "python", "react"]


def test_unique_tags_empty():
    assert unique_tags([]) == []


def test_unique_tags_duplicates_across_projects():
    projects = [
        {"title": "A", "tags": ["Python", "python"]},
        {"title": "B", "tags": ["PYTHON", "Go"]},
    ]
    assert unique_tags(projects) == ["go", "python"]