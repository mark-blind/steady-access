# Architecture

NEXUS HYBRID is one PyQt6 process with a small, explicit split between logic, platform
access and the window. Pure logic lives in `nexus_hybrid/core/`, OS APIs in
`nexus_hybrid/platforms/`, and everything a person sees in `nexus_hybrid/ui/`.

```
app.py
└── nexus_hybrid/
    ├── core/          pure logic and local services (no widgets)
    │   ├── dwell.py       tolerance, cancelling and re-arming the hover gesture
    │   ├── scanning.py    one-switch scanning state
    │   ├── voice.py       command parsing and confirmation rules
    │   ├── phrases.py     phrase board text
    │   ├── reading.py     sentence splitting and reader state
    │   ├── gaze.py        local TCP bridge and screen mapping
    │   ├── apps.py        installed-app discovery and launching
    │   ├── actions.py     safety guard and the action journal
    │   ├── profiles.py    settings and accessibility profiles
    │   ├── tools_registry.py  optional external programs
    │   └── ...
    ├── platforms/     OS accessibility adapters
    │   ├── base.py        AccessibleControl, WindowRef, PlatformAdapter
    │   ├── windows.py     UI Automation through pywinauto
    │   ├── macos.py       AXUIElement / CoreGraphics
    │   └── linux.py       AT-SPI (and a wmctrl fallback)
    └── ui/
        ├── main_window.py shell, sidebar, signals, lifecycle
        ├── pages/         one builder per page, ordered in PAGE_BUILDERS
        ├── mixins/        behaviour grouped by area
        ├── pointer_assist.py  pynput listener and synthetic input
        ├── keyboard_overlay.py, key_bar.py, scan_overlay.py, dwell_hud.py
        └── widgets.py     shared style and widgets
```

## Boundaries

- **Core never imports PyQt6.** A module can be tested without a display and reused by a
  future CLI or remote UI.
- **Pages do not call each other.** They call window mixins, and mixins publish events on
  `EventBus` (`dwell.started`, `voice.intent`, `app.opened`, `safety.lock`, …).
- **OS-specific code is behind `PlatformAdapter`.** Missing native dependencies produce a
  capability message, not an import-time crash.
- **One safety guard** (`core/actions.SafetyGuard`) owns panic lock, dry run and the action
  journal. Helpers check it before acting.

## Threading

The pointer listener, gaze server and audio capture run on worker threads. They only emit
Qt signals; widget work happens on the GUI thread. The scanning grid is a frameless
top-level widget so it can cover the screen without moving the main window.

## Settings

Settings are JSON in the OS user-data folder (`%APPDATA%`, `~/Library/Application Support`
or `~/.config`), never in the repository. `ProfileStore` merges saved values over `DEFAULTS`
and applies accessibility profiles by replacing the whole value set, so an old profile
cannot leave a stale option behind.

## Tests

The suite is offline by design. It covers dwell maths, scanning, command parsing, phrase
text, web addresses, app discovery parsing, settings, the safety journal, the gaze server and
an offscreen construction of every page. Native accessibility and hardware checks are manual
and listed in `docs/COMPATIBILITY.md`.

## Why the old dashboard was retired

The repository used to contain a second, larger "modular accessibility dashboard" beside
this app. It tried to be a screen reader, eye tracker, voice controller and switch scanner at
once, with 15 pages and a much larger config. Its code remains in git history on the
`consolidation` branch's parent; see [LEGACY.md](LEGACY.md).
