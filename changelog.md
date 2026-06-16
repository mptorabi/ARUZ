# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-06-16

### Added
- **Core Engine**: Initial implementation of the syllable analysis logic in `core/syllable.py`.
- **Core Engine**: Added `analyze_line` function to provide a clean API for prosodic data.
- **UI**: Functional Kivy-based interface with Persian/Arabic support.
- **UI**: Custom `PersianInput` class to handle RTL text shaping and alignment.
- **UI**: Integration of `arabic-reshaper` and `python-bidi` for correct text rendering.
- **Assets**: Registered `Amiri-Regular.ttf` for high-quality Persian typography.
- **Legal**: Created Aruz Public License v1.0 (Non-Commercial & Copyleft).
- **Docs**: Professional `README.md` and project roadmap (`TODO.md`).

### Fixed
- Fixed Kivy `TextInput` layout bugs regarding `halign` and `text_size` binding.
- Resolved runtime crashes related to missing font files with proper error handling.
- Fixed import errors in `main.py` by restructuring the package entry points.

### Changed
- Refactored `core/scan.py` to use the new `SyllableData` class instead of deprecated logic.
- Standardized documentation style to concise, single-line English comments.
