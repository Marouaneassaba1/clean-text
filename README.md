# clean-text

Lightweight, dependency-free Python utility to clean and normalize text in
Arabic, French, English and Spanish. Text in other scripts is left intact.

## Features

- Removes Arabic diacritics (tashkeel) and tatweel (ـ)
- Normalizes Arabic letters (أ إ آ ٱ → ا, ى → ي)
- Converts Arabic-Indic and Persian digits to Western digits (٣ → 3)
- Removes Latin accents (é → e, ç → c, ñ → n), optional
- Lowercases text, optional
- Applies Unicode NFKC normalization and collapses extra whitespace
- Pure Python, no dependencies

## Installation

Copy clean_text.py into your project.

## Usage

    from clean_text import clean_text

    clean_text("كـــتاب أَهْلاً ١٢٣")
    # "كتاب اهلا 123"

    clean_text("Éléphant à l'école")
    # "elephant a l'ecole"

    clean_text("Éléphant à l'école", remove_accents=False)
    # "éléphant à l'école"

    clean_text("Hello WORLD", lowercase=False)
    # "Hello WORLD"

## Command line

    python clean_text.py "كـــتاب أَهْلاً ١٢٣"
    # كتاب اهلا 123

## Options

| Parameter | Default | Description |
|-----------|---------|-------------|
| remove_accents | True | Remove Latin accents (é → e, ñ → n) |
| lowercase | True | Convert text to lowercase |

## Notes

- Removing accents can change the meaning of some words
  (e.g. Spanish año becomes ano). Use remove_accents=False to keep them.
- Arabic ى is normalized to ي, which is common for search and matching.

## Use cases

Search indexing, NLP preprocessing, data cleaning, text comparison.
