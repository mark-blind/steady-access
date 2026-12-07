from __future__ import annotations

import pytest

from steady.platforms.base import WindowRef
from steady.platforms.linux import LinuxAdapter, is_task_window
from steady.platforms.macos import (
    MacOSAdapter,
    friendly_role,
    visible_window_rows,
    window_rect_from_bounds,
)


def test_macos_rows_keep_only_real_windows():
    raw = [
        {"kCGWindowLayer": 0, "kCGWindowName": "Inbox", "kCGWindowOwnerName": "Mail", "kCGWindowOwnerPID": 42},
        {"kCGWindowLayer": 0, "kCGWindowName": "", "kCGWindowOwnerName": "Mail", "kCGWindowOwnerPID": 42},
        {"kCGWindowLayer": 25, "kCGWindowName": "Menubar", "kCGWindowOwnerName": "SystemUIServer", "kCGWindowOwnerPID": 3},
        {"kCGWindowLayer": 0, "kCGWindowName": "Wallpaper", "kCGWindowOwnerName": "Window Server", "kCGWindowOwnerPID": 1},
        {"kCGWindowLayer": 0, "kCGWindowName": "Inbox", "kCGWindowOwnerName": "Mail", "kCGWindowOwnerPID": 42},
        {"kCGWindowLayer": 0, "kCGWindowName": "Untitled", "kCGWindowOwnerName": "TextEdit", "kCGWindowOwnerPID": 99},
        {"kCGWindowLayer": "not-a-number", "kCGWindowName": "Broken", "kCGWindowOwnerName": "X", "kCGWindowOwnerPID": 5},
    ]
    rows = visible_window_rows(raw)

    assert [r["title"] for r in rows] == ["Inbox", "Untitled"]
    assert rows[0]["pid"] == 42 and rows[0]["owner"] == "Mail"
    assert rows[1]["pid"] == 99


def test_macos_rows_keep_bounds_and_skip_our_own_windows():
    raw = [
        {
            "kCGWindowLayer": 0,
            "kCGWindowName": "Main",
            "kCGWindowOwnerName": "Steady",
            "kCGWindowOwnerPID": 7,
            "kCGWindowNumber": 100,
            "kCGWindowBounds": {"X": 10, "Y": 20, "Width": 800, "Height": 600},
        },
        {
            "kCGWindowLayer": 0,
            "kCGWindowName": "Inbox",
            "kCGWindowOwnerName": "Mail",
            "kCGWindowOwnerPID": 42,
            "kCGWindowNumber": 101,
            "kCGWindowBounds": {"X": 0, "Y": 0, "Width": 1200, "Height": 900},
        },
    ]
    rows = visible_window_rows(raw, exclude_pid=7)

    assert [row["title"] for row in rows] == ["Inbox"]
    assert rows[0]["number"] == 101
    assert window_rect_from_bounds(rows[0]["bounds"]) == (0, 0, 1200, 900)


def test_macos_roles_use_the_names_the_rest_of_the_app_filters():
    assert friendly_role("AXButton") == "Button"
    assert friendly_role("AXTextField") == "Edit"
    assert friendly_role("AXLink") == "Hyperlink"
    assert friendly_role("AXSomethingNew") == "SomethingNew"
    assert friendly_role(None) == "Control"
    assert window_rect_from_bounds({"Width": 0, "Height": 0}) is None
    assert window_rect_from_bounds("not a dict") is None


def test_macos_adapter_without_frameworks_degrades_cleanly():
    adapter = MacOSAdapter()
    if adapter.Quartz is not None:
        pytest.skip("running on a Mac with PyObjC installed")
    assert adapter.scans_front_controls is True
    assert adapter.can_capture_window is True
    assert adapter.list_windows() == []
    assert adapter.front_window() is None
    assert adapter.capture_window(WindowRef(title="Inbox", handle=None)) is None
    with pytest.raises(RuntimeError):
        adapter.activate_window(WindowRef(title="Inbox", handle=None))


def test_atspi_task_window_roles():
    assert is_task_window("frame", "Firefox")
    assert is_task_window("Dialog", "Save")
    assert is_task_window("window", "Calculator")
    assert not is_task_window("frame", "   ")
    assert not is_task_window("panel", "Something")


def test_linux_adapter_without_atspi_degrades_cleanly():
    adapter = LinuxAdapter()
    if adapter.pyatspi is not None:
        pytest.skip("running on Linux with pyatspi")
    assert adapter.list_windows() == []
    with pytest.raises(RuntimeError):
        adapter.activate_window(WindowRef(title="Firefox", handle=None))
