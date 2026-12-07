"""The native macOS menu bar: About, Preferences, helpers, pages and help.

Qt gives an application a bare menu bar on macOS, which makes the app feel like
a visitor.  These menus are the standard Mac shape, with the accessibility
helpers and every page reachable without hunting through the sidebar.
"""

from __future__ import annotations

import sys

from PyQt6.QtGui import QAction, QKeySequence
from PyQt6.QtWidgets import QMessageBox

from steady import __version__


def _about(win) -> None:
    QMessageBox.about(
        win,
        "About Steady",
        "<b>Steady</b><br>"
        f"Version {__version__}<br><br>"
        "Use this computer with less effort: hover-to-click, a big keyboard, one-key "
        "scanning, phrases, voice commands and a local eye/head-tracker bridge.<br><br>"
        "Everything stays on this Mac. GPL-3.0-or-later.",
    )


def install_macos_menu(win) -> None:
    """Attach the native menu bar; safe to call only on macOS."""
    if sys.platform != "darwin":
        return

    bar = win.menuBar()
    bar.setNativeMenuBar(True)

    app_menu = bar.addMenu("Steady")
    about = QAction("About Steady", win)
    about.setMenuRole(QAction.MenuRole.AboutRole)
    about.triggered.connect(lambda _=False: _about(win))
    app_menu.addAction(about)

    preferences = QAction("Preferences...", win)
    preferences.setMenuRole(QAction.MenuRole.PreferencesRole)
    preferences.setShortcut(QKeySequence.StandardKey.Preferences)
    preferences.triggered.connect(lambda _=False: win._goto("display"))
    app_menu.addAction(preferences)
    app_menu.addSeparator()

    quit_action = QAction("Quit Steady", win)
    quit_action.setMenuRole(QAction.MenuRole.QuitRole)
    quit_action.setShortcut(QKeySequence.StandardKey.Quit)
    quit_action.triggered.connect(win.close)
    app_menu.addAction(quit_action)

    helpers = bar.addMenu("Helpers")
    helpers.addAction("Stop everything", win.stop_everything).setShortcut(QKeySequence("Ctrl+."))
    helpers.addSeparator()
    helpers.addAction("Click for me on/off", win.toggle_dwell)
    helpers.addAction("Big keyboard", win.open_keyboard)
    helpers.addAction("Navigation keys", win.open_key_bar)
    helpers.addAction("One-key scanning", win.start_scanning)
    helpers.addAction("Voice command", win.start_voice)
    helpers.addAction("Read what I copied", win.read_clipboard)
    helpers.addSeparator()
    helpers.addAction("Panic lock on/off", win.toggle_lock)

    go_menu = bar.addMenu("Go")
    for key in win.nav_buttons:
        go_menu.addAction(win._page_label(key), lambda _=False, page=key: win._goto(page))

    help_menu = bar.addMenu("Help")
    help_menu.addAction("Tutorial & help", lambda _=False: win._goto("help"))
    help_menu.addAction("Run self-test", win.run_self_test)
    if win.adapter is not None and hasattr(win.adapter, "open_accessibility_settings"):
        help_menu.addSeparator()
        help_menu.addAction(
            "Open Accessibility settings",
            lambda _=False: _open_permissions(win),
        )


def _open_permissions(win) -> None:
    if win.adapter is None:
        return
    ok, message = win.adapter.open_accessibility_settings()
    win._announce(message, cue="done" if ok else "error")
    if not ok:
        QMessageBox.warning(win, "Could not open settings", message)
