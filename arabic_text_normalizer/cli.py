"""Command line interface: python -m arabic_text_normalizer ..."""

from __future__ import annotations

import argparse
import sys

from .core import normalize, search_key


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="arabic-text-normalizer",
        description="Normalize Arabic text for display or for search matching.",
    )
    parser.add_argument("text", nargs="*", help="text to normalize (quote it)")
    parser.add_argument("--file", "-f", help="read the text from this UTF-8 file instead")
    parser.add_argument(
        "--mode",
        choices=["display", "search"],
        default="display",
        help="display keeps the text readable, search is aggressive (default: display)",
    )
    parser.add_argument("--keep-tashkeel", action="store_true", help="keep diacritics")
    args = parser.parse_args(argv)

    if args.file:
        with open(args.file, encoding="utf-8-sig") as fh:
            source = fh.read()
    elif args.text:
        source = " ".join(args.text)
    else:
        source = sys.stdin.read()

    if args.mode == "search":
        print(search_key(source))
    else:
        print(normalize(source, tashkeel=args.keep_tashkeel))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
