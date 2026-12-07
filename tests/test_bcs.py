from __future__ import annotations

from steady.core.bcs import BCS_LABEL, BCS_PHRASES, is_bcs, language_code
from steady.core.ocr import choose_languages, parse_language_list
from steady.core.phrases import phrase_labels, phrase_text
from steady.core.voice import parse_command, supported_commands_text, voice_keypad


def test_language_names_and_codes():
    assert is_bcs(BCS_LABEL)
    assert is_bcs("bs")
    assert is_bcs("hr-HR")
    assert is_bcs("srp")
    assert not is_bcs("English")
    assert language_code(BCS_LABEL) == "bs"
    assert language_code("English") == "en"


def test_bcs_phrase_board_and_custom_phrases():
    labels = phrase_labels(None, BCS_LABEL)
    assert labels[: len(BCS_PHRASES)] == list(BCS_PHRASES)
    assert "Da" in labels and "Hvala" in labels
    assert phrase_text("Hvala", None, BCS_LABEL) == "Hvala"
    assert phrase_text("Moja rečenica", {"Moja rečenica": "Molim vas"}, BCS_LABEL) == "Molim vas"


def test_bcs_voice_commands_with_and_without_diacritics():
    assert parse_command("klikni").action == "click"
    assert parse_command("čitaj").action == "read_clipboard"
    assert parse_command("citaj ovo").action == "read_clipboard"
    assert parse_command("zaustavi sve").action == "stop_all"
    assert parse_command("zaključaj").action == "lock"
    assert parse_command("zakljucaj sve").action == "lock"
    assert parse_command("tastatura").action == "keyboard"
    assert parse_command("skeniraj").action == "scan"
    assert parse_command("pomoć").action == "help"
    assert parse_command("nazad").argument == "shift+tab"
    assert parse_command("razmak").argument == "space"
    assert parse_command("otkaži").argument == "esc"


def test_bcs_typing_keeps_capitalisation():
    intent = parse_command("napiši Zdravo svijete")
    assert intent.action == "type"
    assert intent.argument == "Zdravo svijete"
    intent = parse_command("unesi Novi red")
    assert intent.argument == "Novi red"


def test_bcs_open_and_switch_commands():
    opened = parse_command("otvori Firefox")
    assert opened.action == "open_app"
    assert opened.argument == "firefox"
    switched = parse_command("prebaci na Word")
    assert switched.action == "focus_window"
    assert switched.argument == "word"
    assert parse_command("switch to Word").action == "focus_window"


def test_bcs_voice_keypad_entries_are_understood():
    commands = voice_keypad(BCS_LABEL)
    assert len(commands) >= 10
    for label, phrase in commands:
        assert label
        assert parse_command(phrase).action != "unknown", phrase


def test_supported_commands_mentions_bcs():
    assert "otvori" in supported_commands_text(BCS_LABEL)
    assert "open" in supported_commands_text("English")


def test_tesseract_language_selection_prefers_bcs_and_falls_back():
    output = "List of available languages (4):\neng\nhrv\nosd\n"
    available = parse_language_list(output)
    assert available == ["eng", "hrv", "osd"]
    assert choose_languages(("bos", "hrv", "srp_latn", "eng"), available) == ["hrv", "eng"]


def test_menu_translation_is_a_separate_switch(tmp_path, monkeypatch):
    import os

    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    import steady.core.profiles as profiles
    from PyQt6.QtWidgets import QApplication, QLabel
    from steady.ui.main_window import MainWindow

    settings = tmp_path / "settings.json"
    settings.write_text('{"global_shortcuts": false}', encoding="utf-8")
    monkeypatch.setattr(profiles, "settings_path", lambda: settings)

    app = QApplication.instance() or QApplication([])
    win = MainWindow(safe_mode=True)
    try:
        assert win.nav_buttons["start"].text().endswith("Start here")
        win.language_combo.setCurrentText(BCS_LABEL)
        app.processEvents()
        # The language switch alone must not change the menu.
        assert win.nav_buttons["start"].text().endswith("Start here")
        assert win.chk_bcs_interface.isEnabled()
        win.chk_bcs_interface.setChecked(True)
        app.processEvents()
        assert win.nav_buttons["start"].text().endswith("Početak")
        assert win.nav_buttons["help"].text().endswith("Uputstvo i pomoć")
        assert win.side_label.text() == "POMOĆNICI"
        heading = win.pages.currentWidget().findChild(QLabel, "Heading")
        assert heading is not None
        assert heading.text() == "Početak"
        win.chk_bcs_interface.setChecked(False)
        app.processEvents()
        assert win.nav_buttons["start"].text().endswith("Start here")
        win.language_combo.setCurrentText("English")
        app.processEvents()
        assert not win.chk_bcs_interface.isEnabled()
        assert win.side_label.text() == "HELPERS"
    finally:
        win.close()
