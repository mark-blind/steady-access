# Steady

**Use a normal laptop with less effort — no eye tracker, switch box or special keyboard required.**

Steady is a desktop companion for people with tremor, limited reach or limited fine
motor control. It adds helpers on top of Windows, macOS and Linux instead of asking the
person to adapt to the computer: hover-to-click, a large on-screen keyboard, one-key
scanning, a phrase board, read-aloud and a local eye/head-tracker bridge.

The difference is the **safety layer**. Every helper can be stopped instantly, tried in dry
run, and the last action is shown with a single Undo where a safe inverse exists.

![Steady, Start here page](docs/images/steady-start.png)

## Download

- **Windows:** [Steady.exe](https://github.com/Max55-lab/steady-access/releases/latest) — one file, nothing to install.
- **macOS:** `Steady-macos.dmg` — open it, drag **Steady** to Applications, then right-click →
  Open the first time. A bare `Steady-macos` binary is published too. Apple Silicon (arm64) only;
  there is no x86_64 build.
- **Linux:** `Steady-linux`, `chmod +x`, then run.

The builds are unsigned, so SmartScreen/Gatekeeper will warn once. Compare the published
`.sha256` before running. Nothing needs an account and nothing is uploaded.

## Who it is for

- People who can move a mouse but cannot reliably press a button (tremor, fatigue, spasticity).
- People who can use one key or one switch and need every task reduced to big choices.
- People who need large text, high contrast or a calmer screen.
- People who already use NVDA, JAWS, VoiceOver or Orca and want motor helpers beside them.

It is **not** a replacement for a full screen reader, and it does not claim to control every
third-party application. See [Limits](#limits).

## Bosnian / Croatian / Serbian (BCS)

Steady can switch its *content* to Bosnian / Croatian / Serbian while keeping the interface
labels in English, so every setting has one predictable name. Choose
**Bosnian / Croatian / Serbian (BCS)** under *Display & comfort* → *Language for phrases,
voice and OCR*. The switch is instant and reversible. A **separate checkbox** on the same
page translates the sidebar menu and page headings when you want that too.

What changes:

- **Interface menu (optional)** — a separate switch translates the sidebar, page titles and
  subtitles. It is off by default, so the menu can stay in English even in BCS mode.
- **Phrase board** — `Da`, `Ne`, `Hvala`, `Molim vas pomozite mi`, `Trebam pauzu` and the rest.
- **Voice commands** — `otvori firefox`, `prebaci na Word`, `čitaj`, `klikni`,
  `skroluj dole`, `napiši zdravo`, `tastatura`, `skeniraj`, `zaključaj`, `zaustavi sve`.
  English commands still work side by side, so a mixed household is fine.
- **Speech output** — picks a Bosnian, Croatian or Serbian system voice when one is installed.
- **Local speech-to-text** — asks Whisper for `bs`. whisper.cpp needs the multilingual
  `ggml-base.bin` model rather than `ggml-base.en.bin`.
- **OCR** — asks Tesseract for `bos+hrv+srp_latn+eng` and silently uses whichever of those
  language packs are installed.

Latin script is used, and commands are accepted with or without diacritics
(`napiši` / `napisi`, `zaključaj` / `zakljucaj`). There is no official Vosk model for BS/HR/SR,
so the app does not pretend to offer offline Vosk recognition for them.

## What makes it different

| Common approach | Steady |
| --- | --- |
| Buy a dedicated eye tracker or switch box | Works with the laptop's existing mouse, keyboard and optional microphone |
| Hover-click utilities cannot tell a tremor from a move | Dwell engine tolerates small shakes, cancels on a real move and disarms after a click |
| Helpers inject input with no safety net | Panic lock, dry run, confirmation for lock, an action journal and one-step undo |
| A local tracker bridge accepts anything on localhost | Token-protected bridge, on by default, with the token shown and copyable |
| Feature lists hide what is unsupported | Honest per-platform limits and a built-in self-test |

## Pages

1. **Start here** — one tile per helper, live status and *Stop everything*.
2. **Hands-free input** — click-for-me, big keyboard, navigation keys, one-key scanning,
   phrase board, voice commands and the eye/head-tracker bridge.
3. **Apps & windows** — installed programs, open windows, and the web section (address,
   search, quick links, saved sites).
4. **Read aloud** — clipboard text one sentence at a time, the app in front, or one window
   through local OCR.
5. **Display & comfort** — profiles, large text, high contrast, calm colours, dyslexia font,
   reduced motion and always-on-top.
6. **External tools** — detects optional programs (OCR, speech engines, screen readers,
   remappers) and runs OCR actions.
7. **Tutorial & help** — walkthrough, panic lock, log, self-test and credits.

## Screenshots

| Hands-free input | BCS language |
| --- | --- |
| ![One-press helpers on the Hands-free input page](docs/images/steady-input.png) | ![Bosnian / Croatian / Serbian selected on Display & comfort](docs/images/steady-bcs.png) |

| Apps & windows | External tools |
| --- | --- |
| ![Installed apps, open windows and the web section](docs/images/steady-apps.png) | ![Detected optional helpers](docs/images/steady-tools.png) |

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate                 # Windows: .venv\Scripts\activate
pip install -r requirements-windows.txt   # or requirements-macos.txt / requirements-linux.txt
python app.py
```

Options:

```bash
python app.py                # normal start with saved settings
python app.py --safe-mode    # factory settings, no global keys, nothing started
python app.py --self-test    # print what this computer is ready for, then exit
```

Only one copy runs at a time. A second start offers the existing window instead of running a
second dwell helper on the same pointer.

### Permissions

- **Windows:** nothing extra for clicks, keys or the F6–F10 helper keys.
- **macOS:** allow *Accessibility* **and** *Input Monitoring* for Python in System Settings →
  Privacy & Security. Without them the app opens but clicks and global keys stay off.
  *Screen Recording* is optional and only needed to read one window with OCR. The self-test
  names each permission separately.
- **Linux:** X11 works. Under Wayland, global pointer capture is restricted; the app reports
  this instead of failing silently.

## The safety model

- **Panic lock (F9 / Stop everything)** stops every helper immediately.
- **Dry run** reports what would happen and sends nothing.
- **Action journal** in the sidebar shows the latest action and one **Undo**. Opening an app
  or switching windows returns you to the previous window; clicks and typing are recorded
  but not undone.
- **Lock confirmation** must be said or pressed twice within 12 seconds.
- **Gaze token** blocks a local program from moving the pointer or clicking on your behalf.
  The bridge only runs while you start it, and only moves the pointer while you allow it.
- **Local only:** no account, no telemetry, no cloud speech. Audio is a temporary WAV.

## Using an eye or head tracker

1. Open **Hands-free input**, set the port, press **Start gaze bridge**.
2. Copy the token shown on the page and send it once:

   ```json
   {"token": "1a2b3c4d"}
   {"x": 0.5, "y": 0.4}
   {"x": 960, "y": 540, "px": true}
   ```

   One JSON object per line to `127.0.0.1:8777`. Normalised coordinates cover every monitor.
3. Turn on **Click for me** to dwell-click where the gaze rests.

Pupil Labs via a small bridge, Tobii bridges, head mice and custom scripts all work. If you
trust every program on the machine, clear *Require the token* — the page states the risk.

## Limits (honest)

- Not a replacement for NVDA, JAWS, VoiceOver or Orca; use them together.
- Built-in camera eye tracking is **not** implemented. The bridge expects a tracker program.
- "Read the app in front" and "Scan the app in front" only see controls another app exposes
  to the OS accessibility API. Many apps expose little or nothing.
- Window reading photographs one window and runs Tesseract locally; it misses scrolled-out
  text and needs Tesseract installed.
- Voice commands need an external speech engine. Without one, F10 opens an on-screen command
  keypad that works with a single switch.
- The packaged builds are unsigned.
- .deb/.msi installers, auto-update and code signing are not included.

## Development

```bash
python -m pip install -r requirements-dev.txt   # pytest; install a platform requirements file first
python -m py_compile app.py steady/core/*.py steady/platforms/*.py \
    steady/ui/*.py steady/ui/pages/*.py steady/ui/mixins/*.py
QT_QPA_PLATFORM=offscreen python -m pytest -q
```

Structure:

- `steady/core/` — pure logic: dwell, scanning, voice parsing, phrases, reading, web
  addresses, gaze bridge, app discovery, tool registry, profiles, speech, feedback,
  diagnostics, single instance, launch helpers, safety guard and action journal.
- `steady/platforms/` — Windows UIA, macOS AX, Linux AT-SPI adapters and window switching.
- `steady/ui/pages/` — one module per page, in sidebar order (`PAGE_BUILDERS`).
- `steady/ui/mixins/` — window behaviour by area: dwell, scanning, voice, gaze, apps,
  reading, phrases, settings, safety, status and keyboard.
- `tests/` — 70+ offline tests; no camera, microphone or display required.

CI runs the compile step and test suite on Windows, macOS and Linux with an offscreen Qt
platform. Tagging `v*` builds one-file binaries and publishes checksums.

## Packaging

```bash
python -m pip install pyinstaller
python -m PyInstaller steady.spec
```

Build on the OS you want to ship; PyInstaller does not cross-compile. The result is
`dist/Steady` (`.exe` on Windows).

## Docs

- [Architecture](docs/ARCHITECTURE.md)
- [Safety model](docs/SAFETY.md)
- [Compatibility and limits](docs/COMPATIBILITY.md)
- [Optional integrations](docs/INTEGRATIONS.md)
- [Credits](docs/CREDITS.md)
- [Why the old dashboard was retired](docs/LEGACY.md)
- [Changelog](CHANGELOG.md)

## Licence

GPL-3.0-or-later. PyQt6 is GPLv3, so a closed-source build needs a commercial Qt licence.
