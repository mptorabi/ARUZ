# core/scan.py
from core.normalize import normalize_persian_text
from core.syllable import scan_word


def scan_line(text: str):
    # Return prosodic pattern for a full line
    text = normalize_persian_text(text)

    words = text.split()

    pattern = []

    for word in words:
        weight = scan_word(word)
        pattern.append(weight)

    return "".join(pattern)
