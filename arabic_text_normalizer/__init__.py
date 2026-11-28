"""Normalization helpers for Arabic text used in search, matching and cleanup."""

from .core import (
    collapse_whitespace,
    is_arabic,
    normalize,
    normalize_punctuation,
    search_key,
    strip_bidi_marks,
    strip_tashkeel,
    strip_tatweel,
    to_ascii_digits,
    unify_alef,
    unify_hamza,
    unify_ta_marbuta,
    unify_ya,
)

__all__ = [
    "normalize",
    "search_key",
    "strip_tashkeel",
    "strip_tatweel",
    "strip_bidi_marks",
    "to_ascii_digits",
    "unify_alef",
    "unify_ya",
    "unify_hamza",
    "unify_ta_marbuta",
    "normalize_punctuation",
    "collapse_whitespace",
    "is_arabic",
]

__version__ = "1.0.0"
