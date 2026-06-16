# core/scan.py
from core.normalize import normalize_persian_text
from core.syllable import analyze_line


def scan_line(text: str):
    # normalize input text
    text = normalize_persian_text(text)

    # get structured syllable data
    results = analyze_line(text)

    # join weights into a single string
    return "".join([s.weight for s in results])
