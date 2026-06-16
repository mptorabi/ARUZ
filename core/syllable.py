# core/syllable.py

LONG_VOWELS = {"ا", "و", "ی"}

CONSONANTS = {
    "ب","پ","ت","ث","ج","چ","ح","خ","د","ذ","ر","ز","ژ","س","ش",
    "ص","ض","ط","ظ","ع","غ","ف","ق","ک","گ","ل","م","ن","ه"
}

def is_vowel(char: str) -> bool:
    # Check if char is long vowel
    return char in LONG_VOWELS


def syllabify_word(word: str):
    # Split word into CV-based syllables
    syllables = []
    i = 0
    n = len(word)

    while i < n:
        onset = ""
        nucleus = ""
        coda = ""

        # Assign onset
        if word[i] in CONSONANTS:
            onset = word[i]
            i += 1

        # Assign nucleus
        if i < n and is_vowel(word[i]):
            nucleus = word[i]
            i += 1
        else:
            nucleus = "∅"

        # Detect consonant cluster
        cluster = ""
        while i < n and word[i] in CONSONANTS:
            cluster += word[i]
            i += 1

        # Split cluster if needed
        if len(cluster) == 0:
            coda = ""
        elif len(cluster) == 1:
            coda = cluster
        else:
            coda = cluster[0]
            i -= (len(cluster) - 1)

        syllables.append((onset, nucleus, coda))

    return syllables


def syllable_weight(syllable):
    # Return prosodic weight
    onset, nucleus, coda = syllable

    if nucleus in LONG_VOWELS:
        return "–"

    if coda:
        return "–"

    return "⏑"


def scan_word(word: str):
    # Return word prosodic pattern
    syllables = syllabify_word(word)
    return "".join(syllable_weight(s) for s in syllables)
