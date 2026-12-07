"""Recording, local transcription and turning words into actions."""

from __future__ import annotations

import threading
import time

from PyQt6.QtWidgets import QMessageBox

from steady.core.apps import find_app, launch_app
from steady.core.voice import (
    available_backends,
    needs_confirmation,
    parse_command,
    recognize_file,
    supported_commands_text,
    voice_keypad,
)
from steady.ui.audio_recorder import AudioRecorder
from steady.ui.scan_overlay import ScanAction, ScanOverlay
from steady.ui.widgets import action_button


class VoiceMixin:
    """Recording, local transcription and turning words into actions."""
    def start_voice(self) -> None:
        if self.guard.locked:
            QMessageBox.warning(self, "Panic lock", "The panic lock is on.")
            return
        if not available_backends():
            self.open_voice_keypad()
            return
        if self.recorder is None:
            self.recorder = AudioRecorder(seconds=self.voice_len_slider.value(), parent=self)
            self.recorder.finished.connect(self._on_voice_clip)
            self.recorder.failed.connect(self._on_voice_failed)
            self.recorder.level.connect(self.voice_progress.setValue)
        self.recorder.seconds = self.voice_len_slider.value()
        ok, msg = self.recorder.start()
        if not ok:
            self.voice_status.setText(msg)
            QMessageBox.warning(self, "Voice input", msg)
            return
        self.voice_status.setText(msg + " Speak now, or press Stop listening.")
        self.voice_progress.setValue(0)
        self._update_banner()

    def stop_voice(self) -> None:
        if self.recorder is not None:
            self.recorder.stop()

    # ---------- the fallback that needs no microphone or engine ----------
    def open_voice_keypad(self) -> None:
        """One-switch command grid, scanned with the same Space/arrow keys as scanning."""
        # F10 arrives twice when the local shortcut and the global key are both
        # on; a second full-screen grid would be impossible to close again.
        if self.command_scan is not None:
            if self.command_scan.isVisible():
                self.command_scan.raise_()
                return
            self.command_scan.stop()
            self.command_scan = None
        if self.scan is not None:
            self.scan.stop()
            self.scan = None
        self._goto("input", announce=False)
        self._announce(
            "No speech engine is installed, so here are the commands as buttons. "
            "Space chooses the highlighted one; Escape cancels.",
            cue="done",
        )
        self.voice_status.setText(
            "No speech engine found - use the command buttons, or install one from External tools."
        )
        commands = voice_keypad(self._language_name())
        overlay = ScanOverlay(
            [ScanAction(phrase, label) for label, phrase in commands],
            self,
            title="Voice commands",
        )
        overlay.chosen.connect(self.run_voice_phrase)
        overlay.cancelled.connect(self._on_command_scan_closed)
        self.command_scan = overlay
        overlay.start(interval_ms=self.scan_slider.value(), columns=int(self.scan_columns.currentText()))
        self.bus.publish("voice.keypad", {"commands": len(commands)})

    def _on_command_scan_closed(self) -> None:
        self.command_scan = None
        self._update_banner()

    def run_voice_phrase(self, phrase: str) -> None:
        """Run a keypad command through exactly the same path as spoken words."""
        self.command_scan = None
        self.voice_status.setText(f"Command: {phrase}")
        self.bus.publish("voice.command", {"phrase": phrase})
        self._run_intent(parse_command(phrase, self.store.data.get("custom_phrases")), phrase)

    def _on_voice_failed(self, message: str) -> None:
        self.voice_status.setText(message)
        self.bus.publish("voice.failed", {"error": message})
        self._update_banner()

    def _on_voice_clip(self, path: str) -> None:
        self.voice_status.setText("Transcribing on this computer...")
        self.bus.publish("voice.recorded", {"path": path})

        language = "bs" if self._is_bcs() else "en"

        def work() -> None:
            text, err = recognize_file(path, language)
            self.voice_done.emit(text, err)

        threading.Thread(target=work, daemon=True).start()

    def _on_voice_done(self, text: str, error: str) -> None:
        self._update_banner()
        if error:
            self.voice_status.setText(error)
            QMessageBox.warning(self, "Voice input", error)
            return
        self.voice_status.setText(f"Heard: {text}")
        self.bus.publish("voice.transcript", {"text": text})
        self._run_intent(parse_command(text, self.store.data.get("custom_phrases")), text)

    def _run_intent(self, intent, spoken: str = "") -> None:
        action, argument = intent.action, intent.argument
        if self.guard.locked and action not in ("lock", "stop_all", "help"):
            self.voice_status.setText("The panic lock is on, so nothing was sent.")
            self._speak("The panic lock is on.")
            return
        if needs_confirmation(intent):
            pending = self._pending_voice.get("action")
            fresh = time.monotonic() - float(self._pending_voice.get("at", 0.0)) <= 12.0
            if pending != action or not fresh:
                self._pending_voice = {"action": action, "at": time.monotonic()}
                hint = f"Say or press '{spoken.strip() or action}' again within 12 seconds to confirm."
                self.voice_status.setText(hint)
                self.bus.publish("voice.confirm", {"action": action})
                self._speak("Please say or press it again to confirm.")
                return
            self._pending_voice = {}
        self.bus.publish("voice.intent", {"action": action, "argument": argument})
        if action == "focus_window":
            self._focus_named_window(argument)
            return
        if action == "open_app":
            app = find_app(self.apps, argument)
            if app is None:
                self._speak(f"I could not find an app called {argument}.")
                self.voice_status.setText(f"No installed app matched '{argument}'. Rescan on Apps & windows.")
                return
            previous = self.adapter.front_window() if self.adapter is not None else None
            ok, msg = launch_app(app)
            self.voice_status.setText(msg)
            if not ok:
                self._speak(msg)
            else:
                undo = (lambda: self._return_to_window(previous)) if previous is not None else None
                self.record_action("Open app", app.name, undo)
            return
        if action == "read_clipboard":
            self.read_clipboard()
        elif action == "click":
            ok, msg = self.pointer.click()
            self.voice_status.setText("Clicked." if ok else msg)
            if ok:
                self.record_action("Click", "voice command")
        elif action == "key":
            ok, _msg = self.pointer.send_key(argument)
            if ok:
                self.record_action("Key", argument)
        elif action == "type":
            ok, _msg = self.pointer.type_text(argument)
            if ok:
                self.record_action("Type", argument)
        elif action == "scroll":
            self.pointer.scroll(argument)
            self.record_action("Scroll", argument)
        elif action == "keyboard":
            self.open_keyboard()
        elif action == "scan":
            self.start_scanning()
        elif action == "help":
            self._goto("help")
        elif action == "lock":
            self.toggle_lock()
        elif action == "stop_all":
            self.stop_everything()
        else:
            self._speak("I did not understand that. " + supported_commands_text(self._language_name()))

    def _focus_named_window(self, argument: str) -> None:
        """Switch to a window whose title contains the spoken name."""
        target = (argument or "").strip().lower()
        if not target:
            return
        windows = self.windows
        if self.adapter is not None:
            try:
                windows = self.adapter.list_windows() or windows
            except Exception:
                pass
        matches = [w for w in windows if target in (w.title or "").lower()]
        if not matches:
            self.voice_status.setText(f"No open window matched '{argument}'. Open the app first.")
            self._speak(f"I could not find an open window called {argument}.")
            return
        window = matches[0]
        previous = self.adapter.front_window() if self.adapter is not None else None
        try:
            self.adapter.activate_window(window)
        except Exception as exc:
            self.voice_status.setText(f"Could not switch: {exc}")
            self._speak(f"I could not switch to {window.title}.")
            return
        self.voice_status.setText(f"Switched to {window.title}")
        undo = (lambda: self._return_to_window(previous)) if previous is not None else None
        self.record_action("Switch window", window.title, undo)

    def _rebuild_voice_keypad(self) -> None:
        """Redraw the no-microphone command grid after a language change."""
        layout = getattr(self, "voice_keypad", None)
        if layout is None:
            return
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()
        for index, (label, phrase) in enumerate(voice_keypad(self._language_name())):
            button = action_button(label, lambda _=False, p=phrase: self.run_voice_phrase(p), False, 52)
            layout.addWidget(button, index // 3, index % 3)
