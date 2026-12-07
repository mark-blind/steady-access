"""Small macOS process-level helpers that have no Qt or UI dependency.

App Nap can throttle a background process's timers and network reads.  Steady
must keep its dwell timer, scanning speed and gaze socket responsive while the
user is in another app, so a helper activity is held only while one of those
helpers is actually active.  Everywhere else this class is a no-op.
"""

from __future__ import annotations

import sys

# NSActivityUserInitiatedAllowingIdleSystemSleep: keep timers and I/O prompt
# but still let the display and the system go to sleep normally.
_NS_ACTIVITY_USER_INITIATED_ALLOWING_IDLE_SLEEP = 0x00FFFFFF


class MacOSActivity:
    """Hold one macOS "don't nap this process" activity while a helper runs."""

    def __init__(self, reason: str = "Steady helper is active") -> None:
        self._reason = reason
        self._token = None
        self._enabled = sys.platform == "darwin"
        self._active = False

    @property
    def active(self) -> bool:
        return self._active

    def set_active(self, active: bool) -> None:
        if not self._enabled:
            return
        if active:
            self._begin()
        else:
            self._end()

    def _begin(self) -> None:
        if self._active:
            return
        try:
            from Foundation import NSProcessInfo  # type: ignore

            token = NSProcessInfo.processInfo().beginActivityWithOptions_reason_(
                _NS_ACTIVITY_USER_INITIATED_ALLOWING_IDLE_SLEEP,
                self._reason,
            )
        except Exception:
            self._enabled = False
            return
        if token is None:
            self._enabled = False
            return
        self._token = token
        self._active = True

    def _end(self) -> None:
        if not self._active:
            return
        token, self._token = self._token, None
        self._active = False
        if token is None:
            return
        try:
            from Foundation import NSProcessInfo  # type: ignore

            NSProcessInfo.processInfo().endActivity_(token)
        except Exception:
            pass
