# Changelog

## Unreleased — consolidation

- One application in the repository: **Steady** moved to the root after the product rename;
  the older 21k-line dashboard was retired (kept in git history).
- The app, package, spec, settings folder and builds are consistently named Steady.
- Pages reduced from 8 to 7 by folding web browsing into *Apps & windows*; **External tools**
  stays a separate page.
- Bosnian / Croatian / Serbian (BCS) mode: BCS phrase board, voice commands with or without
  diacritics, a BCS system-voice preference, Whisper language selection and BCS-first
  Tesseract OCR. A separate switch translates the sidebar menu and page headings; the rest
  of the page text stays in English unless that switch is on.
- macOS releases now include an **arm64-only** `Steady-macos.dmg` (Apple Silicon) with its own
  `.sha256` checksum, alongside the bare binary.
- macOS parity and polish: the AX adapter now tracks the app you were last in, lists windows
  without Steady itself, reads and presses another app's controls with the same role names as
  Windows, switches windows reliably, and reads one window through `screencapture` with the
  same local OCR flow. The self-test reports Accessibility, Input Monitoring and Screen
  Recording separately, and Screen Recording is optional.
- macOS native details: a real menu bar (About, Preferences, Helpers, Go, Help), the system UI
  font instead of an Arial fallback, App Nap suppressed only while a helper is active, and
  `NSMicrophoneUsageDescription`, category and minimum-version keys in the app bundle.
- Safety: the sidebar now shows the last helper action and offers one Undo (app launches and
  window switches return to the previous window).
- Safety: destructive `lock` still needs a double confirmation; the action journal records
  every helper action.
- Security: the local gaze bridge now requires a per-session token by default. The token is
  shown on the page and copyable; a client must send it before any coordinates.
- Docs: new product README, architecture, safety model, compatibility matrix, integrations
  and legacy notes.
- CI/release workflows now run from the repository root; the PyInstaller spec was renamed.
- Credits trimmed to the libraries and optional tools the app actually uses.

## 1.0.0

- First public one-file builds for Windows, macOS and Linux.
- Hover-to-click with tremor tolerance, big keyboard, navigation keys, one-key scanning,
  phrase board, voice commands, local gaze bridge, read-aloud, OCR window reading,
  accessibility profiles and self-test.
