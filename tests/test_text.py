import pytest

from textkit import slugify, truncate, word_count


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("Hello, World!", "hello-world"),
        ("  spaces   everywhere ", "spaces-everywhere"),
        ("Crème brûlée", "creme-brulee"),
        ("", ""),
    ],
)
def test_slugify(value, expected):
    assert slugify(value) == expected


def test_word_count():
    assert word_count("one two  three") == 3
    assert word_count("") == 0


def test_truncate_keeps_short_text():
    assert truncate("short", 10) == "short"


def test_truncate_cuts_long_text():
    assert truncate("a long sentence", 8) == "a lon..."


def test_truncate_rejects_tiny_limit():
    with pytest.raises(ValueError):
        truncate("anything", 2)
