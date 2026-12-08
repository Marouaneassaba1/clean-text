"""clean_text - lightweight text cleaner for Arabic, French, English and Spanish.

Usage:
    from clean_text import clean_text

    clean_text("كـــتاب أَهْلاً ١٢٣")        # "كتاب اهلا 123"
    clean_text("Éléphant à l'école")        # "elephant a l'ecole"
    clean_text("Éléphant", remove_accents=False)   # "éléphant"
"""

import re
import unicodedata

_all_ = ["clean_text", "strip_latin_accents"]

# Arabic diacritics (tashkeel) and Quranic marks
ARABIC_MARKS = re.compile(r"[\u0617-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]")

# Arabic letter normalization + tatweel removal
ARABIC_LETTERS = str.maketrans({
    "أ": "ا",
    "إ": "ا",
    "آ": "ا",
    "ٱ": "ا",
    "ى": "ي",
    "\u0640": None,  # tatweel ـ
})

# Arabic-Indic and Persian digits -> Western digits
DIGITS = str.maketrans(
    "٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹",
    "01234567890123456789",
)

# Latin accents (French, Spanish, ...)
LATIN_ACCENTS = re.compile(r"[\u0300-\u036f]")
SPACES = re.compile(r"\s+")


def strip_latin_accents(text):
    """Remove Latin accents: é -> e, ç -> c, ñ -> n ..."""
    text = unicodedata.normalize("NFD", text)
    text = LATIN_ACCENTS.sub("", text)
    return unicodedata.normalize("NFC", text)


def clean_text(text, remove_accents=True, lowercase=True):
    """Clean and normalize text in Arabic, French, English and Spanish.

    Other scripts are left intact.

    Args:
        text: input string.
        remove_accents: remove Latin accents (é -> e, ñ -> n).
        lowercase: convert text to lowercase.
    """
    if not text:
        return ""

    text = unicodedata.normalize("NFKC", text)
    text = ARABIC_MARKS.sub("", text)
    text = text.translate(ARABIC_LETTERS)
    text = text.translate(DIGITS)

    if remove_accents:
        text = strip_latin_accents(text)
    if lowercase:
        text = text.casefold()

    return SPACES.sub(" ", text).strip()


if _name_ == "_main_":
    import sys

    print(clean_text(" ".join(sys.argv[1:])))
