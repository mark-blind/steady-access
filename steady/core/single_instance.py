"""One copy of the app per user, so two dwell helpers never fight over the pointer."""

from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Optional

from PyQt6.QtCore import QLockFile

from steady.core.profiles import settings_path


def acquire_instance_lock() -> Optional[QLockFile]:
    """Return a held lock, or None when another copy already has it."""
    path = settings_path().parent / "steady.lock"
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except Exception:
        path = Path(tempfile.gettempdir()) / "steady.lock"
    lock = QLockFile(str(path))
    lock.setStaleLockTime(0)  # a lock left by a crash must not block a new start
    return lock if lock.tryLock(0) else None
