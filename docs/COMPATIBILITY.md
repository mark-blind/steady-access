# Compatibility and limits

Capabilities are reported by the built-in self-test (`python app.py --self-test`) and by the
*Tutorial & help* page. A feature is listed as ready only when the matching OS API is found.

## Platform matrix

| Feature | Windows | macOS | Linux (X11) | Linux (Wayland) |
| --- | --- | --- | --- | --- |
| Hover-to-click | ✅ | ✅ | ✅ | ⚠️ restricted global pointer |
| Big keyboard / navigation keys | ✅ | ✅ | ✅ | ✅ |
| One-key scanning (own choices) | ✅ | ✅ | ✅ | ✅ |
| Read app in front | ✅ UIA | ✅ AX | ✅ AT-SPI | ⚠️ AT-SPI, depends on desktop |
| Scan another app's controls | ✅ | ✅ | ✅ AT-SPI | ⚠️ depends on desktop |
| Switch windows | ✅ | ✅ | ✅ AT-SPI / wmctrl | ⚠️ often refused |
| Read one window (OCR) | ✅ | ✅ | ✅ | ✅ |
| Global F6–F10 keys | ✅ | ✅ | ✅ | ⚠️ depends on compositor |
| Voice commands | ✅ | ✅ | ✅ | ✅ |
| Gaze bridge | ✅ | ✅ | ✅ | ✅ |

✅ works · ⚠️ depends on the OS permission or desktop · ❌ not implemented

## Native dependencies

| OS | Package | Needed for |
| --- | --- | --- |
| Windows | `pywinauto`, `pywin32` | UI Automation, window list and control activation |
| macOS | `pyobjc-framework-Quartz`, `pyobjc-framework-Cocoa` | AX tree, window switching, permission checks, foreground tracking. Window OCR uses the built-in `screencapture` tool and needs Screen Recording permission. |
| Linux | `pyatspi` (system package) + accessibility bus | AT-SPI tree and activation |

Without them the app still runs; reading and scanning another app report a setup message.

## Not implemented

- Camera-based eye tracking. The app accepts coordinates from a tracker program over TCP.
- Full screen reading or Braille. Use NVDA, JAWS, VoiceOver or Orca.
- Controlling apps that expose no accessibility tree and have no OCR text.
- Reading text scrolled out of view in a single-window OCR capture.
- Signed installers, auto-update and a plugin marketplace.

## Manual checks before a release

1. `python app.py --self-test` on each OS.
2. Dwell click in a text editor with the default 1.2 s / 20 px settings.
3. Drag: first hover holds, second hover releases.
4. One-key scan inside Steady and *Scan the app in front* in a browser.
5. Gaze bridge with and without the token.
6. Panic lock and Undo after opening an app.
7. Screen reader announces page changes and control names (NVDA / Orca / VoiceOver).
