from __future__ import annotations

from nexus_hybrid.core.actions import SafetyGuard
from nexus_hybrid.ui.pointer_assist import PointerAssist


def test_guard_starts_unlocked_and_live():
    guard = SafetyGuard()
    assert guard.locked is False
    assert guard.dry_run is False


def test_dry_run_suppresses_click_keys_typing_and_scroll():
    pointer = PointerAssist()
    pointer.dry_run = True
    for ok, msg in (
        pointer.click(),
        pointer.send_key("tab"),
        pointer.type_text("hello"),
        pointer.scroll("down"),
        pointer.move_to(10, 10),
    ):
        assert ok is True, msg
        assert "Dry run" in msg


def test_live_pointer_reports_missing_tracking():
    pointer = PointerAssist()
    ok, msg = pointer.click()
    assert ok is False
    assert "not running" in msg.lower()


def test_panic_lock_blocks_every_pointer_action():
    pointer = PointerAssist()
    pointer.locked = True
    for ok, msg in (
        pointer.click(),
        pointer.right_click(),
        pointer.send_key("tab"),
        pointer.type_text("hello"),
        pointer.scroll("down"),
        pointer.move_to(10, 10),
    ):
        assert ok is False, msg
        assert "Panic lock" in msg


def test_journal_records_and_undoes_the_newest_action():
    guard = SafetyGuard()
    calls = []

    def restore():
        calls.append("restored")
        return True, "Returned to the previous window."

    guard.record("Open app", "Editor", restore)
    record, message = guard.undo_last()
    assert record is not None and record.label == "Open app"
    assert calls == ["restored"]
    assert "Returned" in message
    assert guard.last() is None


def test_undo_failure_keeps_the_record_for_a_retry():
    guard = SafetyGuard()
    guard.record("Switch window", "Browser", lambda: (False, "Permission denied."))
    record, message = guard.undo_last()
    assert record is not None
    assert "Permission" in message
    assert guard.last() is not None


def test_journal_skips_actions_without_an_undo():
    guard = SafetyGuard()
    guard.record("Click", "left click at 10, 10")
    assert guard.last_undoable() is None
    record, message = guard.undo_last()
    assert record is None
    assert "nothing" in message.lower()


def test_journal_is_bounded():
    guard = SafetyGuard(max_journal=3)
    for i in range(5):
        guard.record("Type", str(i))
    assert [r.detail for r in guard.journal] == ["2", "3", "4"]
