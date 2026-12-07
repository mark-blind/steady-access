# Changelog

## Unreleased — consolidation

- One application in the repository: NEXUS HYBRID moved to the root; the older 21k-line
  dashboard was retired (kept in git history).
- Pages reduced from 8 to 7 by folding web browsing into *Apps & windows*.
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
