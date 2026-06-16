import re

DIACRITICS_PATTERN = re.compile(r"[\u064B-\u065F\u0640]")
PUNCTUATION_PATTERN = re.compile(r'[!"#$%&\'()*+,-./:;<=>?@\[\\\]^_`{|}~،؛؟]')
INVISIBLE_CHARS_PATTERN = re.compile(
    r"[\u200B\u200C\u200D\u200E\u200F\u202A-\u202E\u2060]"
)

def normalize_persian_text(text: str) -> str:
    """Normalize Persian text for prosody analysis."""

    if not text:
        return ""

    # Remove BOM if present.
    text = text.replace("\uFEFF", "")

    # Unify Arabic characters to Persian forms.
    text = (
        text.replace("ي", "ی")
            .replace("ئ", "ی")
            .replace("ك", "ک")
            .replace("ۀ", "ه")
    )

    # Remove diacritics and tatweel.
    text = DIACRITICS_PATTERN.sub("", text)

    # Remove invisible Unicode chars.
    text = INVISIBLE_CHARS_PATTERN.sub("", text)

    # Replace special spaces with normal space.
    text = (
        text.replace("\u00A0", " ")
            .replace("\u2009", " ")
            .replace("\u200A", " ")
            .replace("\u202F", " ")
    )

    # Remove punctuation.
    text = PUNCTUATION_PATTERN.sub("", text)

    # Collapse repeated spaces.
    text = " ".join(text.split())

    return text.strip()
