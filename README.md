# Arabic text normalizer

Small, dependency-free Python helpers that normalize Arabic text so two spellings of the same word compare equal.

Built while working with Arabic legal documents: court names, client names and case references arrive written in several ways ("أحمد" and "احمد", "مصطفى" and "مصطفي", "محكمة" and "محكمه", Arabic-Indic or Latin digits), and any search or match has to survive that.

## What it does

- removes diacritics (tashkeel) and tatweel/kashida
- unifies alef forms (أ إ آ ٱ → ا) and alef maqsura (ى → ي), with optional hamza seats (ؤ ئ) and ta marbuta (ة → ه)
- converts Arabic-Indic and extended Arabic-Indic digits to 0-9
- removes invisible bidi control characters, zero-width spaces and a BOM
- converts Arabic punctuation to Latin on request
- `search_key()`: one aggressive setting for matching two strings
- `is_arabic()`: share of Arabic letters in a string

## Install

```bash
pip install -e .
```

No dependencies; Python 3.9+.

## Use

```python
from arabic_text_normalizer import normalize, search_key, is_arabic

normalize("  محكمة   شمال  القاهرة ")          # 'محكمة شمال القاهرة'
normalize("مَحْكَمَة")                          # diacritics kept by default
normalize("مَحْكَمَة", tashkeel=True)           # 'محكمة'

search_key("قضية، رقم ١٢٣")                     # 'قضيه رقم 123'
search_key("أحمد مُحَمَّد") == search_key("احمد محمد")   # True
is_arabic("محكمة استئناف القاهرة")               # True
```

Command line:

```bash
arabic-text-normalizer "محـــكمة"
arabic-text-normalizer --mode search "قضية، رقم ١٢٣"
cat names.txt | arabic-text-normalizer --mode search
```

## Tests

```bash
python -m unittest discover -s tests -t .
```

## Scope

It normalizes text; it does not stem, spell-check or translate. Display normalization deliberately keeps the text readable (diacritics, ta marbuta and hamza seats stay unless you ask otherwise), while `search_key()` is the aggressive mode meant only for comparison.

## License

MIT © 2026 Ahmed Abou Elezz
