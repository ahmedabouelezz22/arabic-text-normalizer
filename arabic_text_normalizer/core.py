"""Core normalization functions.

Every function is pure: it takes a string and returns a new string.
`normalize()` combines them with explicit flags, and `search_key()` is the
aggressive setting meant for comparing two pieces of Arabic text.
"""

from __future__ import annotations

import re

# Harakat, tanween, shadda, sukun, superscript alef and Quranic marks.
_TASHKEEL = "\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed"
_TASHKEEL_RE = re.compile("[" + _TASHKEEL + "]")
_TATWEEL_RE = re.compile("\u0640")
# Bidi controls, zero-width and BOM characters that break string comparison.
_BIDI_RE = re.compile("[\u200b\u200e\u200f\u202a-\u202e\u2066-\u2069\ufeff]")
_WHITESPACE_RE = re.compile(r"\s+")

_DIGITS = str.maketrans(
    "\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669"
    "\u06f0\u06f1\u06f2\u06f3\u06f4\u06f5\u06f6\u06f7\u06f8\u06f9",
    "01234567890123456789",
)
_ALEF = str.maketrans({"\u0623": "\u0627", "\u0625": "\u0627", "\u0622": "\u0627",
                       "\u0671": "\u0627", "\u0672": "\u0627", "\u0673": "\u0627"})
_YA = str.maketrans({"\u0649": "\u064a"})
_HAMZA = str.maketrans({"\u0624": "\u0648", "\u0626": "\u064a"})
_TA_MARBUTA = str.maketrans({"\u0629": "\u0647"})
_PUNCTUATION = str.maketrans({"\u060c": ",", "\u061b": ";", "\u061f": "?",
                              "\u06d4": ".", "\u066b": ".", "\u066c": ","})

_PUNCT_RE = re.compile(r"[^\w\s\u0600-\u06ff]")
_ARABIC_LETTER_RE = re.compile("[\u0621-\u064a\u066e-\u06d3\u06fa-\u06ff]")
_LETTER_RE = re.compile(r"[^\W\d_]", re.UNICODE)


def strip_tashkeel(text: str) -> str:
    """Remove Arabic diacritics (harakat, tanween, shadda, sukun)."""
    return _TASHKEEL_RE.sub("", text)


def strip_tatweel(text: str) -> str:
    """Remove the kashida / tatweel character (U+0640) used for stretching."""
    return _TATWEEL_RE.sub("", text)


def strip_bidi_marks(text: str) -> str:
    """Remove bidi control characters, zero-width spaces and a BOM."""
    return _BIDI_RE.sub("", text)


def to_ascii_digits(text: str) -> str:
    """Convert Arabic-Indic and extended Arabic-Indic digits to 0-9."""
    return text.translate(_DIGITS)


def unify_alef(text: str) -> str:
    """Map all alef forms (أ إ آ ٱ) to a bare alef."""
    return text.translate(_ALEF)


def unify_ya(text: str) -> str:
    """Map alef maqsura (ى) to yeh (ي)."""
    return text.translate(_YA)


def unify_hamza(text: str) -> str:
    """Map hamza carriers to their seat letter (ؤ -> و, ئ -> ي)."""
    return text.translate(_HAMZA)


def unify_ta_marbuta(text: str) -> str:
    """Map ta marbuta (ة) to heh (ه). Useful when matching names."""
    return text.translate(_TA_MARBUTA)


def normalize_punctuation(text: str) -> str:
    """Convert Arabic punctuation marks to their Latin equivalents."""
    return text.translate(_PUNCTUATION)


def collapse_whitespace(text: str) -> str:
    """Collapse runs of whitespace (including newlines) into single spaces."""
    return _WHITESPACE_RE.sub(" ", text).strip()


def normalize(
    text: str,
    *,
    tashkeel: bool = False,
    tatweel: bool = True,
    alef: bool = True,
    ya: bool = True,
    hamza: bool = False,
    ta_marbuta: bool = False,
    digits: bool = True,
    bidi: bool = True,
    punctuation: bool = False,
    whitespace: bool = True,
) -> str:
    """Normalize Arabic text with explicit, independent switches.

    Defaults keep the text readable (tashkeel is preserved, ta marbuta and
    hamza seats are preserved) while removing the things that most often break
    string comparison: tatweel, alef variants, alef maqsura, Arabic-Indic
    digits and invisible bidi characters.
    """
    if not text:
        return ""
    out = text
    if bidi:
        out = strip_bidi_marks(out)
    if tashkeel:
        out = strip_tashkeel(out)
    if tatweel:
        out = strip_tatweel(out)
    if alef:
        out = unify_alef(out)
    if ya:
        out = unify_ya(out)
    if hamza:
        out = unify_hamza(out)
    if ta_marbuta:
        out = unify_ta_marbuta(out)
    if digits:
        out = to_ascii_digits(out)
    if punctuation:
        out = normalize_punctuation(out)
    if whitespace:
        out = collapse_whitespace(out)
    return out


def search_key(text: str) -> str:
    """Aggressive normalization for matching two Arabic strings.

    Use it for names, court names, party names and free-text search: two
    spellings of the same word end up identical. Do not use it for display.
    """
    out = normalize(
        text,
        tashkeel=True,
        tatweel=True,
        alef=True,
        ya=True,
        hamza=True,
        ta_marbuta=True,
        digits=True,
        bidi=True,
        punctuation=True,
        whitespace=True,
    )
    out = _PUNCT_RE.sub(" ", out)
    out = collapse_whitespace(out)
    return out.casefold()


def is_arabic(text: str, threshold: float = 0.5) -> bool:
    """True when at least `threshold` of the letters in `text` are Arabic."""
    letters = _LETTER_RE.findall(text)
    if not letters:
        return False
    arabic = _ARABIC_LETTER_RE.findall(text)
    return (len(arabic) / len(letters)) >= threshold
