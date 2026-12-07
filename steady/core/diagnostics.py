"""Self-test: what this computer has, and what still needs setting up.

Used by ``python app.py --self-test`` and by the Tutorial & help page. Every
check is read-only: nothing is installed, started or sent anywhere.
"""

from __future__ import annotations

import os
import platform
import sys
from dataclasses import dataclass
from typing import List

from steady.core.profiles import settings_path
from steady.core.voice import available_backends


@dataclass(frozen=True)
class Check:
    name: str
    ok: bool
    detail: str
    optional: bool = False


def _adapter_checks(adapter) -> List[Check]:
    if adapter is None:
        return [Check("Platform adapter", False, "no accessibility adapter for this system")]
    try:
        ok, message = adapter.availability()
    except Exception as exc:
        ok, message = False, str(exc)
    checks = [
        Check("Platform adapter", True, adapter.platform_name),
        Check("Other apps' controls", ok, message),
    ]
    extra = getattr(adapter, "extra_checks", None)
    if callable(extra):
        try:
            for item in extra():
                name, passed, detail = item[:3]
                optional = bool(item[3]) if len(item) > 3 else False
                checks.append(Check(str(name), bool(passed), str(detail), optional))
        except Exception:
            pass
    return checks


def _speech_check(speech) -> Check:
    if speech is None:
        try:
            from steady.core.speech import SpeechOutput

            speech = SpeechOutput()
        except Exception as exc:
            return Check("Spoken voice", False, str(exc))
    if getattr(speech, "available", False):
        return Check("Spoken voice", True, "system text-to-speech is ready")
    return Check("Spoken voice", False, getattr(speech, "error", "") or "no text-to-speech engine")


def run_checks(adapter=None, speech=None) -> List[Check]:
    """All checks, in the order they are shown. Never raises."""
    checks = [Check("Python", sys.version_info >= (3, 10), platform.python_version())]
    try:
        from PyQt6.QtCore import QT_VERSION_STR

        checks.append(Check("Qt (PyQt6)", True, f"Qt {QT_VERSION_STR}"))
    except Exception as exc:
        checks.append(Check("Qt (PyQt6)", False, f"not available: {exc}"))

    path = settings_path()
    folder = path.parent if path.parent.exists() else path.parent.parent
    checks.append(Check("Settings file", os.access(folder, os.W_OK), str(path)))

    if adapter is None:
        try:
            from steady.platforms.factory import create_adapter

            adapter = create_adapter()
        except Exception:
            adapter = None
    checks.extend(_adapter_checks(adapter))
    checks.append(_speech_check(speech))

    try:
        import pynput  # noqa: F401

        checks.append(Check("Pointer and key sending", True, "pynput is installed"))
    except Exception as exc:
        checks.append(Check("Pointer and key sending", False, f"install pynput: {exc}"))

    try:
        from steady.ui.audio_recorder import AudioRecorder

        found = AudioRecorder().available
        checks.append(
            Check(
                "Microphone",
                True,
                "a default microphone was found" if found else "none found (optional: only voice commands need one)",
            )
        )
    except Exception as exc:
        checks.append(Check("Microphone", True, f"could not check ({exc}) (optional)"))

    backends = available_backends()
    checks.append(
        Check(
            "Voice commands",
            True,
            "speech engine: " + ", ".join(backends)
            if backends
            else "no speech engine - the on-screen command keypad works without one (F10)",
        )
    )
    return checks


def all_ok(checks: List[Check]) -> bool:
    return all(check.ok for check in checks if not check.optional)


def format_report(checks: List[Check]) -> str:
    lines = ["Steady self-test", ""]
    for check in checks:
        suffix = " (optional)" if check.optional else ""
        lines.append(f"[{'OK' if check.ok else '--'}] {check.name}: {check.detail}{suffix}")
    required = [check for check in checks if not check.optional]
    optional = [check for check in checks if check.optional]
    passed = sum(1 for check in required if check.ok)
    label = "checks" if not optional else "required checks"
    lines.extend(["", f"{passed} of {len(required)} {label} passed."])
    if optional:
        found = sum(1 for check in optional if check.ok)
        lines.append(f"{found} of {len(optional)} optional checks ready.")
    return "\n".join(lines)
