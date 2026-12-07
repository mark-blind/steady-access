# Optional integrations

NEXUS HYBRID detects these programs; it never installs or updates them. The *External tools*
page shows what is found and where to get the rest.

## Reading and documents

| Tool | Why |
| --- | --- |
| Tesseract OCR | Reads one window the user picks. Install the language packs you need. |
| OCRmyPDF + Ghostscript | Adds a searchable text layer to a scanned PDF. The source file is never overwritten. |

## Speech

| Tool | Why |
| --- | --- |
| whisper.cpp | Offline voice commands on a normal CPU. |
| OpenAI Whisper | Alternative offline recogniser with stronger accented speech. |
| Coqui TTS | Optional clearer offline voice. |

Without a speech engine, voice buttons fall back to the on-screen command keypad on F10, so a
single switch still works.

## Screen readers

Use NVDA (Windows), VoiceOver (macOS) or Orca (Linux) for complete screen reading and Braille.
NEXUS adds motor helpers beside them and does not mute or replace them.

## Keyboard and pointer helpers

Microsoft PowerToys and AutoHotkey on Windows, Karabiner-Elements on macOS, keyd and Solaar on
Linux, and Stylus in the browser. These are optional and independent of NEXUS.

## Accessibility audits

Lighthouse and axe-core are useful when checking a website before relying on it. They are not
part of the desktop app.
