# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller recipe: one file, no console window.

    python -m pip install pyinstaller
    python -m PyInstaller steady.spec

Build on the OS you want to ship - PyInstaller does not cross-compile.
The result is a single ``dist/Steady`` (``.exe`` on Windows).
"""

import os
import sys

from steady import __version__

_hidden = [
    "pynput",
    "pynput.keyboard",
    "pynput.mouse",
    "pyttsx3",
    "pyttsx3.drivers",
    "PyQt6.QtMultimedia",
]
if sys.platform == "win32":
    _hidden += ["pyttsx3.drivers.sapi5", "pywinauto", "pywin32"]
elif sys.platform == "darwin":
    _hidden += ["pyttsx3.drivers.nsss"]
else:
    _hidden += ["pyttsx3.drivers.espeak"]

a = Analysis(
    ["app.py"],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=_hidden,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name=os.environ.get("STEADY_BINARY_NAME", "Steady"),
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    # Apple Silicon only: the macOS dmg ships a native arm64 app, no x86_64 build.
    target_arch="arm64" if sys.platform == "darwin" else None,
    codesign_identity=None,
    entitlements_file=None,
)

# On macOS the same one-file executable is wrapped in a double-clickable
# ``Steady.app``; the release workflow turns that into a .dmg.
if sys.platform == "darwin":
    app = BUNDLE(
        exe,
        name="Steady.app",
        icon=None,
        bundle_identifier="app.steady.accessibility",
        info_plist={
            "CFBundleName": "Steady",
            "CFBundleDisplayName": "Steady",
            "CFBundleShortVersionString": __version__,
            "CFBundleVersion": __version__,
            "CFBundleIdentifier": "app.steady.accessibility",
            "LSApplicationCategoryType": "public.app-category.utilities",
            "LSMinimumSystemVersion": "11.0",
            "NSHighResolutionCapable": True,
            "NSRequiresAquaSystemAppearance": False,
            "NSMicrophoneUsageDescription": (
                "Steady records your voice only while you hold a voice command, "
                "and transcribes it on this Mac."
            ),
            "NSHumanReadableCopyright": "GPL-3.0-or-later",
        },
    )
