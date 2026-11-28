import unittest

from arabic_text_normalizer import (
    is_arabic,
    normalize,
    normalize_punctuation,
    search_key,
    strip_bidi_marks,
    strip_tashkeel,
    to_ascii_digits,
    unify_alef,
)


class TashkeelTests(unittest.TestCase):
    def test_strips_harakat(self):
        self.assertEqual(strip_tashkeel("مَحْكَمَة"), "محكمة")

    def test_keeps_letters_only_text(self):
        self.assertEqual(strip_tashkeel("محكمة"), "محكمة")


class TatweelTests(unittest.TestCase):
    def test_removes_kashida(self):
        self.assertEqual(normalize("محـــكمة"), "محكمة")


class AlefTests(unittest.TestCase):
    def test_unifies_alef_forms(self):
        self.assertEqual(unify_alef("أحمد إبراهيم آمنة"), "احمد ابراهيم امنة")


class DigitTests(unittest.TestCase):
    def test_arabic_indic_digits(self):
        self.assertEqual(to_ascii_digits("١٢٣٤"), "1234")

    def test_extended_arabic_indic_digits(self):
        self.assertEqual(to_ascii_digits("۵۶۷"), "567")


class PunctuationTests(unittest.TestCase):
    def test_arabic_punctuation(self):
        self.assertEqual(normalize_punctuation("نعم، لا؛ ربما؟"), "نعم, لا; ربما?")


class BidiTests(unittest.TestCase):
    def test_removes_invisible_marks(self):
        self.assertEqual(strip_bidi_marks("\u200fمحكمة\u200e"), "محكمة")


class NormalizeTests(unittest.TestCase):
    def test_defaults_keep_readable_text(self):
        self.assertEqual(normalize("  محكمة   شمال  القاهرة "), "محكمة شمال القاهرة")

    def test_defaults_keep_tashkeel(self):
        self.assertEqual(normalize("مَحْكَمَة"), "مَحْكَمَة")

    def test_tashkeel_flag(self):
        self.assertEqual(normalize("مَحْكَمَة", tashkeel=True), "محكمة")

    def test_ta_marbuta_off_by_default(self):
        self.assertEqual(normalize("محكمة"), "محكمة")

    def test_empty_string(self):
        self.assertEqual(normalize(""), "")


class SearchKeyTests(unittest.TestCase):
    def test_two_spellings_match(self):
        self.assertEqual(search_key("أحمد مُحَمَّد"), search_key("احمد محمد"))

    def test_ta_marbuta_variants_match(self):
        self.assertEqual(search_key("محكمة"), search_key("محكمه"))

    def test_alef_maqsura_matches_yeh(self):
        self.assertEqual(search_key("مصطفى"), search_key("مصطفي"))

    def test_punctuation_is_ignored(self):
        self.assertEqual(search_key("قضية، رقم ١٢٣"), search_key("قضيه رقم 123"))

    def test_latin_is_casefolded(self):
        self.assertEqual(search_key("Cairo Court"), search_key("cairo court"))


class IsArabicTests(unittest.TestCase):
    def test_arabic_text(self):
        self.assertTrue(is_arabic("محكمة استئناف القاهرة"))

    def test_english_text(self):
        self.assertFalse(is_arabic("Cairo Court of Appeal"))

    def test_empty_text(self):
        self.assertFalse(is_arabic(""))


if __name__ == "__main__":
    unittest.main()
