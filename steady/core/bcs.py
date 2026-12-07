"""Bosnian / Croatian / Serbian (BCS) support.

The app speaks English by default.  This module adds a focused BCS mode for
the parts that matter most to a person using it: the phrase board, spoken
commands, the local speech engine, and OCR.  The interface chrome stays in
English, so every setting still has one predictable name.

The three languages share most of their vocabulary.  Where they differ, the
common Latin-script forms are accepted on their own, with or without
diacritics (for example ``napiši`` and ``napisi``).
"""

from __future__ import annotations

from typing import Tuple

BCS_LABEL = "Bosnian / Croatian / Serbian (BCS)"
LANGUAGE_CHOICES: Tuple[str, ...] = ("English", BCS_LABEL)

# BCS phrase board.  Short enough to stay readable as large buttons.
BCS_PHRASES: Tuple[str, ...] = (
    "Da",
    "Ne",
    "Hvala",
    "Molim vas pomozite mi",
    "Trebam pauzu",
    "Sačekajte molim vas",
    "Zdravo",
    "Doviđenja",
    "Više",
    "Stani",
)

# Tesseract language data, most specific first.  Engines that only have one
# or two packs are handled by ocr.language_argument().
BCS_TESSERACT_LANGUAGES: Tuple[str, ...] = ("bos", "hrv", "srp_latn", "eng")

# Tags found in voices and speech engines.  Includes both BCS and English
# names because pyttsx3 reports different values per platform.
BCS_SPEECH_TAGS: Tuple[str, ...] = (
    "bs",
    "hr",
    "sr",
    "bos",
    "hrv",
    "srp",
    "bosnian",
    "croatian",
    "serbian",
)

BCS_WHISPER_CODE = "bs"


def is_bcs(language: str) -> bool:
    """True for the BCS choice (or a plain BCS language code)."""

    value = str(language or "").strip().lower()
    return value.startswith(("bosnian", "croatian", "serbian", "bcs", "bs", "hr", "sr"))


def language_code(language: str) -> str:
    """Whisper / speech language code for a stored language choice."""

    return BCS_WHISPER_CODE if is_bcs(language) else "en"


def bcs_phrases(language: str) -> Tuple[str, ...]:
    return BCS_PHRASES if is_bcs(language) else ()


# Voice keypad: (button label, exact phrase handed to parse_command).
BCS_VOICE_KEYPAD: Tuple[Tuple[str, str], ...] = (
    ("Čitaj kopirano", "čitaj"),
    ("Klikni", "klikni"),
    ("Tab", "tab"),
    ("Prethodno", "nazad"),
    ("Enter", "enter"),
    ("Razmak", "razmak"),
    ("Escape", "escape"),
    ("Skroluj gore", "skroluj gore"),
    ("Skroluj dole", "skroluj dole"),
    ("Velika tastatura", "tastatura"),
    ("Skeniranje", "skeniraj"),
    ("Pomoć", "pomoć"),
    ("Zaključaj (dva puta)", "zaključaj"),
    ("Zaustavi sve", "zaustavi sve"),
)
