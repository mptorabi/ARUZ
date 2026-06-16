# core/syllable.py

LONG_VOWELS = {"ا", "و", "ی"}
CONSONANTS = {
    "ب","پ","ت","ث","ج","چ","ح","خ","د","ذ","ر","ز","ژ","س","ش",
    "ص","ض","ط","ظ","ع","غ","ف","ق","ک","گ","ل","م","ن","ه"
}

# structure for processed syllables
class SyllableData:
    def __init__(self, text, weight):
        self.text = text
        self.weight = weight

def is_vowel(char: str) -> bool:
    # check for long vowels
    return char in LONG_VOWELS

def syllabify_word(word: str):
    # split word into raw components
    syllables = []
    i, n = 0, len(word)
    while i < n:
        onset, nucleus, coda = "", "", ""
        if i < n and word[i] in CONSONANTS:
            onset = word[i]
            i += 1
        if i < n and is_vowel(word[i]):
            nucleus = word[i]
            i += 1
        cluster = ""
        while i < n and word[i] in CONSONANTS:
            cluster += word[i]
            i += 1
        if len(cluster) == 0: coda = ""
        elif len(cluster) == 1: coda = cluster
        else:
            coda = cluster[0]
            i -= (len(cluster) - 1)
        syllables.append((onset, nucleus, coda))
    return syllables

def syllable_weight(syllable):
    # calculate weight of a single syllable
    _, nucleus, coda = syllable
    if nucleus in LONG_VOWELS or coda: return "–"
    return "⏑"

def analyze_line(line: str):
    # main interface for UI
    results = []
    words = line.split()
    for word in words:
        raw_syllables = syllabify_word(word)
        for s in raw_syllables:
            # rebuild syllable text from components
            txt = "".join([part for part in s if part != ""])
            wgt = syllable_weight(s)
            results.append(SyllableData(txt, wgt))
    return results
