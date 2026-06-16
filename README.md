# Aruz

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![License](https://img.shields.io/badge/license-APL%20v1.0-green)
![Status](https://img.shields.io/badge/status-alpha-orange)

Persian prosody analyzer based on classical Aruz meter.

## Overview
Aruz is a specialized tool designed to analyze Persian poetry through computational linguistics. It performs precise syllabification, rhythmic weight extraction, and prosodic pattern matching using a custom-built NLP core tailored for the Persian phonetic system.

## Key Features
- Phonetic Syllabification: Accurately splits Persian text into phonological syllables.
- Rhythmic Weight Detection: Extracts short (⏑) and long (–) syllable patterns.
- Persian-Ready UI: Fully integrated RTL support using arabic-reshaper and python-bidi.
- Core Decoupling: The analysis engine is independent of the Kivy UI, allowing for CLI or Web integration.

## Tech Stack
- Language: Python 3.9+
- GUI Framework: Kivy 2.3.0
- Text Processing: arabic-reshaper, python-bidi
- Core Algorithms: Rule-based syllabification based on Persian prosodic (Aruz) standards.

## Project Architecture
The project follows a modular structure for scalability:
- core/: Contains the NLP logic.
    - syllable.py: Core syllabification engine and SyllableData class.
    - scan.py: High-level analysis and weight extraction interface.
- ui/: Kivy layouts and application logic.
    - app.py: UI event handling and RTL rendering management.
- assets/: Static resources including Persian typography (Amiri Font).

## Roadmap
Future development focuses on:
- Poetic Licenses (Ikhtiyarat): Detection of Tashdid, Taskin, and more.
- Meter Database: Identification of traditional Persian Behour.
- Advanced Normalization: Intelligent handling of Archaic Persian orthography.

See TODO.md for a detailed technical roadmap.

## License
This project is licensed under the **Aruz Public License v1.0**. 

### Key Terms:
- **Non-Commercial**: Usage is strictly limited to personal, research, and educational purposes. Commercial redistribution or paid integration is prohibited.
- **Copyleft**: Any derivatives or modifications must remain open-source under the same license terms.
- **Attribution**: Original authorship must be preserved.

For the full legal text, please refer to the [LICENSE](./LICENSE) file.

## Installation and Setup
To get started with Aruz, clone the repository and install the dependencies:
```bash
git clone https://github.com/yourusername/aruz.git
cd aruz
pip install -r requirements.txt
python main.py
