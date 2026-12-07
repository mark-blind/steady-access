"""The eye/head tracker bridge and pointer movement from gaze data."""

from __future__ import annotations

import secrets

from PyQt6.QtGui import QGuiApplication
from PyQt6.QtWidgets import QApplication, QMessageBox

from nexus_hybrid.core.gaze import map_to_screen, virtual_desktop
from nexus_hybrid.ui.widgets import restyle


class GazeMixin:
    """The eye/head tracker bridge and pointer movement from gaze data."""

    def _set_gaze_running(self, running: bool, message: str = "") -> None:
        self.gaze_btn.setText("Stop gaze bridge" if running else "Start gaze bridge")
        self.gaze_btn.setObjectName("Primary" if running else "")
        restyle(self.gaze_btn)
        self.gaze_status.setText(message)
        self.bus.publish("gaze.toggled", {"running": running})
        self._update_banner()

    def toggle_gaze(self) -> None:
        if self.gaze.running:
            self.gaze.stop()
            self._set_gaze_running(False, "Gaze bridge stopped.")
            self._announce("Gaze bridge stopped.", cue="off")
            return
        try:
            port = int(self.gaze_port_edit.text() or 8777)
        except ValueError:
            port = 8777
        self.gaze.port = port

        require = getattr(self, "chk_gaze_token", None)
        require = require.isChecked() if require is not None else True
        if require:
            token = getattr(self, "_gaze_token", "")
            if not token:
                # Shown in the page so the tracker script can send it once.
                token = secrets.token_hex(4)
                self._gaze_token = token
        else:
            token = ""
        self.gaze.token = token

        ok, msg = self.gaze.start()
        if not ok:
            self.gaze_status.setText(msg)
            QMessageBox.warning(self, "Gaze bridge", msg)
            return
        self.store.data["gaze_port"] = port
        self.store.data["gaze_require_token"] = require
        edit = getattr(self, "gaze_token_edit", None)
        if edit is not None:
            edit.setText(token)
        if require:
            self.gaze_status.setText(
                f"{msg}. First send the token, then gaze points:\n"
                f'{{"token": "{token}"}}\n{{"x": 0.5, "y": 0.4}}'
            )
        else:
            self.gaze_status.setText(
                f"{msg}. Token check is off, so any local program can send coordinates."
            )
        self._set_gaze_running(True, self.gaze_status.text())
        self._announce("Gaze bridge is listening.", cue="on")

    def copy_gaze_token(self) -> None:
        token = getattr(self, "_gaze_token", "")
        if not token:
            token = self.gaze_token_edit.text()
        QApplication.clipboard().setText(token)
        self.gaze_status.setText("Gaze token copied to the clipboard.")

    @staticmethod
    def _screen_rects() -> list[tuple[int, int, int, int]]:
        """Every monitor's rectangle, so gaze reaches the whole desktop."""
        rects = []
        for screen in QGuiApplication.screens():
            geometry = screen.geometry()
            rects.append((geometry.x(), geometry.y(), geometry.width(), geometry.height()))
        return rects

    def _on_gaze(self, x: float, y: float, is_px: bool) -> None:
        if self.guard.locked:
            return
        if is_px:
            sx, sy = int(x), int(y)
        else:
            left, top, width, height = virtual_desktop(self._screen_rects())
            offset_x, offset_y = map_to_screen(x, y, width, height)
            sx, sy = left + offset_x, top + offset_y
        ok, msg = self.pointer.move_to(sx, sy)
        if ok:
            self._pointer_pos = (sx, sy)
            self.gaze_status.setText(f"Gaze input: {sx}, {sy}  ({self.gaze.clients} tracker connected)")
        else:
            self.gaze_status.setText(msg)
