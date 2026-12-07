"""Small Tesseract helpers shared by window reading and the OCR buttons.

The app never bundles language data.  Tesseract reports which packs are
installed; we ask for BCS first when that language is selected and quietly
fall back to English when a pack is missing.  This keeps one missing language
pack from making OCR fail completely.
"""

from __future__ import annotations

import shutil
import subprocess
from functools import lru_cache
from typing import Iterable, List

from steady.core.bcs import BCS_TESSERACT_LANGUAGES


def parse_language_list(output: str) -> List[str]:
    """Read the language codes from ``tesseract --list-langs`` output."""
    languages: List[str] = []
    for line in (output or "").splitlines():
        value = line.strip()
        if not value or value.lower().startswith("list of available"):
            continue
        # Some builds print "eng  English"; only the code matters.
        code = value.split()[0]
        if code and code not in languages:
            languages.append(code)
    return languages


@lru_cache(maxsize=1)
def installed_languages() -> tuple[str, ...]:
    exe = shutil.which("tesseract")
    if not exe:
        return ()
    try:
        proc = subprocess.run(
            [exe, "--list-langs"],
            capture_output=True,
            text=True,
            timeout=10,
        )
    except Exception:
        return ()
    # --list-langs writes its banner to stderr on some builds.
    return tuple(parse_language_list((proc.stdout or "") + "\n" + (proc.stderr or "")))


def choose_languages(preferred: Iterable[str], available: Iterable[str]) -> List[str]:
    """Keep only installed packs, preserving the caller's priority order."""
    have = set(available)
    return [code for code in preferred if code in have]


def language_argument(bcs: bool) -> str:
    """A Tesseract ``-l`` value, or an empty string to use its default."""
    if not bcs:
        return ""
    chosen = choose_languages(BCS_TESSERACT_LANGUAGES, installed_languages())
    return "+".join(chosen)


def tesseract_command(path: str, bcs: bool = False) -> List[str]:
    """The command for ``path`` to stdout, with the best available languages."""
    command = ["tesseract", path, "stdout"]
    languages = language_argument(bcs)
    if languages:
        command += ["-l", languages]
    return command
