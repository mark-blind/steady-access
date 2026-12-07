# Why the old dashboard was retired

Before this consolidation the repository held two desktop applications:

1. `modular-accessibility-dashboard` at the repository root: about 21,000 lines, 15 pages,
   six adapters (eye tracking, voice, screen reader, switch access, app discovery, app
   control) and more than twenty cross-cutting services.
2. `NEXUS_HYBRID/`: about 7,500 lines and eight pages, built around one idea — a normal
   laptop, usable with less effort, with no special hardware.

The two overlapped heavily and neither was clearly the product. Only NEXUS had CI and
release builds, yet the root project carried the repository name, the 539-line README and
the larger test suite. That is a scope problem, not a feature gap.

## What was kept

- NEXUS as the application, moved to the repository root.
- Its hover-click, keyboard, scanning, phrase board, reading, display and help pages.
- The web section, folded into *Apps & windows*.
- The safety ideas from the old root project, in a smaller form: panic lock, dry run, a
  visible action journal and one-step undo for app/window changes.

## What was removed

- The second application, its 15 pages, six adapters, adaptive/face/user profiles, routines,
  task recorder, form filler, simulation, metrics, audit, OCR-PDF tool and browser
  companion.
- Dated build-status documents, presentations and the 189-repository triage CSV.
- The long catalogue of unrelated "credited by request" projects.

The removed code is still in git history. The commit before the consolidation branch has the
complete old tree; it is intentionally not maintained.
