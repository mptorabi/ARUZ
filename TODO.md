# Aruz Project TODO

## NLP & Core Logic
- [ ] Implement "Poetic Licenses" (Ikhtiyarat) detection engine:
    - [ ] Handle "Taskin" (e.g., -- instead of ⏑⏑).
    - [ ] Handle "Ghalb" (Metathesis).
    - [ ] Handle "Imaleh" and vowel changes.
- [ ] Integrate Meter Database (SQLite/JSON) for rhythmic pattern matching.
- [ ] Implement automated "Bahr" name identification (e.g., Hazaj-e Mosamman).
- [ ] Logic for "Haj-e Keshideh" resolution into (– ⏑) or (– –).
- [ ] Refine "Tashdid" and "Vav-e Atf" prosodic impact.
- [ ] Implement a fuzzy-logic scoring system for best-fit meter matching.

## Technical Debt & Refactoring
- [ ] Decouple UI logic from core syllable analysis.
- [ ] Standardize exception handling for irregular Persian orthography.
- [ ] Create a comprehensive Unit Test suite for rhythmic patterns.

## Data & Storage
- [ ] Design schema for "Behour" and their variations (Zahafat).
- [ ] Build a dictionary for common poetic exceptions and archaic forms.

## UI/UX Enhancements
- [ ] Display detected "Bahr" name and "Afayil" (e.g., Maf'oolon).
- [ ] Visual indicator for applied Poetic Licenses in the output.
- [ ] Real-time meter validation during typing.
