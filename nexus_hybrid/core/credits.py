from __future__ import annotations

# Projects this app actually uses or interoperates with.  External programs are
# detected, never bundled or installed automatically.
CREDITS = [
    {"name": "Qt / PyQt6", "url": "https://github.com/qt/qtbase", "release": "6.6+", "platforms": "Win/Mac/Linux", "use": "Desktop widgets and the application shell (PyQt6 bindings from Riverbank Computing)."},
    {"name": "pynput", "url": "https://github.com/moses-palmer/pynput", "release": "1.7+", "platforms": "Win/Mac/Linux", "use": "Pointer and keyboard input used by the helpers."},
    {"name": "pyttsx3", "url": "https://github.com/nateshmbhat/pyttsx3", "release": "2.90+", "platforms": "Win/Mac/Linux", "use": "Local text-to-speech through the system voice."},
    {"name": "NVDA", "url": "https://github.com/nvaccess/nvda", "release": "2024+", "platforms": "Windows", "use": "Screen-reader interoperability target for reading the app in front."},
    {"name": "Tesseract OCR", "url": "https://github.com/tesseract-ocr/tesseract", "release": "5.x", "platforms": "Win/Mac/Linux", "use": "Optional OCR for one window the user picks."},
    {"name": "OCRmyPDF", "url": "https://github.com/ocrmypdf/OCRmyPDF", "release": "16+", "platforms": "Win/Mac/Linux", "use": "Optional searchable-PDF action."},
    {"name": "Ghostscript", "url": "https://github.com/ArtifexSoftware/ghostpdl", "release": "10.x", "platforms": "Win/Mac/Linux", "use": "PDF backend used by OCRmyPDF."},
    {"name": "whisper.cpp", "url": "https://github.com/ggml-org/whisper.cpp", "release": "1.x", "platforms": "Win/Mac/Linux", "use": "Optional offline speech recognition for voice commands."},
    {"name": "OpenAI Whisper", "url": "https://github.com/openai/whisper", "release": "2024+", "platforms": "Win/Mac/Linux", "use": "Optional offline speech recognition backend."},
    {"name": "Coqui TTS", "url": "https://github.com/coqui-ai/TTS", "release": "0.22", "platforms": "Win/Mac/Linux", "use": "Optional higher-quality offline voice."},
    {"name": "OpenCV", "url": "https://github.com/opencv/opencv", "release": "4.x", "platforms": "Win/Mac/Linux", "use": "Optional image handling for OCR and future camera work."},
    {"name": "OpenDyslexic", "url": "https://github.com/antijingoist/opendyslexic", "release": "current", "platforms": "Win/Mac/Linux", "use": "Optional dyslexia-friendly font."},
    {"name": "FocusWriter", "url": "https://github.com/gottcode/focuswriter", "release": "1.9", "platforms": "Win/Mac/Linux", "use": "Reference for the calm, distraction-free display mode."},
    {"name": "Microsoft PowerToys", "url": "https://github.com/microsoft/PowerToys", "release": "0.80+", "platforms": "Windows", "use": "Optional system-level keyboard and window helpers."},
    {"name": "AutoHotkey", "url": "https://github.com/AutoHotkey/AutoHotkey", "release": "2.x", "platforms": "Windows", "use": "Optional user scripting alongside the app."},
    {"name": "Karabiner-Elements", "url": "https://github.com/pqrs-org/Karabiner-Elements", "release": "14+", "platforms": "macOS", "use": "Optional deep key remapping."},
    {"name": "keyd", "url": "https://github.com/rvaiya/keyd", "release": "2.x", "platforms": "Linux", "use": "Optional key remapping on Linux."},
    {"name": "Solaar", "url": "https://github.com/pwr-Solaar/Solaar", "release": "1.1+", "platforms": "Linux", "use": "Optional Logitech pointer and button settings."},
    {"name": "Stylus", "url": "https://github.com/openstyles/stylus", "release": "2.x", "platforms": "Browser", "use": "Optional per-site readability styling."},
    {"name": "Lighthouse", "url": "https://github.com/GoogleChrome/lighthouse", "release": "12+", "platforms": "Browser", "use": "Optional accessibility audit workflow."},
    {"name": "axe-core", "url": "https://github.com/dequelabs/axe-core", "release": "4.x", "platforms": "Browser", "use": "Optional accessibility rules engine."},
]
