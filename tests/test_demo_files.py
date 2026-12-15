"""Checks the files that test changes add under demo/.

A file containing the marker below fails the build, so a broken change can be
put through the queue on purpose.
"""

from pathlib import Path

import pytest

DEMO = Path(__file__).resolve().parent.parent / "demo"
BREAK_MARKER = "BREAK-THE-BUILD"

FILES = sorted(p for p in DEMO.rglob("*") if p.is_file() and p.name != ".gitkeep")


@pytest.mark.parametrize("path", FILES, ids=lambda p: str(p.relative_to(DEMO)))
def test_demo_file(path):
    text = path.read_text(encoding="utf-8")
    assert text.strip(), "file is empty"
    assert BREAK_MARKER not in text, "file asks to break the build"
