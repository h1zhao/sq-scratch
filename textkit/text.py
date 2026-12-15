import re
import unicodedata


def slugify(value: str) -> str:
    """Lower-case ASCII words joined by hyphens."""
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-")
    return value.lower()


def word_count(value: str) -> int:
    return len(value.split())


def truncate(value: str, limit: int, suffix: str = "...") -> str:
    """Cut ``value`` to at most ``limit`` characters, suffix included."""
    if limit < len(suffix):
        raise ValueError("limit is shorter than the suffix")
    if len(value) <= limit:
        return value
    return value[: limit - len(suffix)] + suffix
