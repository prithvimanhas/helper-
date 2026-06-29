"""
translate_cli.py

Command-line English translator powered by Argos Translate.

Unlike a hardcoded list, this auto-detects every installed
English -> X language package, so it scales as you add packages
without touching the code.
"""

import argparse
import sys

try:
    from argostranslate import translate
except ImportError:
    print("ERROR: argostranslate is not installed. Run: pip install argostranslate")
    sys.exit(1)


def get_english_translations() -> dict:
    """Return {target_code: (target_name, Translation)} for every
    installed English -> X translation pair."""
    installed_languages = translate.get_installed_languages()

    en_lang = next(
        (lang for lang in installed_languages if lang.code == "en"), None)
    if en_lang is None:
        print("ERROR: English language package not installed.")
        return {}

    return {t.to_lang.code: (t.to_lang.name, t) for t in en_lang.translations_from}


def choose_language(pairs: dict):
    """Interactively prompt the user to pick a target language."""
    print("Available translations:")
    for code, (name, _) in sorted(pairs.items()):
        print(f"  {code} - {name}")

    choice = input("\nEnter a language code: ").strip().lower()
    if choice not in pairs:
        print(f"Invalid choice: '{choice}'")
        return None
    return choice


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Translate English text using Argos Translate."
    )
    parser.add_argument(
        "-t", "--target", help="Target language code (e.g. de, ja)")
    parser.add_argument("-x", "--text", help="English text to translate")
    args = parser.parse_args()

    pairs = get_english_translations()
    if not pairs:
        sys.exit(1)

    target_code = args.target
    if target_code is None:
        target_code = choose_language(pairs)
        if target_code is None:
            sys.exit(1)
    elif target_code not in pairs:
        print(f"ERROR: English -> {target_code} translation not available.")
        print(f"Installed options: {', '.join(sorted(pairs))}")
        sys.exit(1)

    text = args.text if args.text is not None else input(
        "Enter English text: ")

    _, translation = pairs[target_code]
    print("\nTranslated text:")
    print(translation.translate(text))


if __name__ == "__main__":
    main()
