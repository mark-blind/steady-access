# Safety model

NEXUS HYBRID injects real input into other applications. That is useful, and it is also the
main risk in the product, so safety is treated as a feature rather than a footnote.

## Local threat model

The realistic failure modes are:

1. A helper acts when the person did not mean it (tremor, a resting hand, a misheard command).
2. A helper acts on the wrong window because focus changed.
3. Another local program talks to the gaze bridge and moves or clicks the pointer.
4. A mistaken action cannot be inspected or reversed.

## Controls

| Control | What it does | Where |
| --- | --- | --- |
| Panic lock | Stops dwell, scanning and other helpers; ignores new helper actions | Tutorial & help, F9 |
| Stop everything | Stops all helpers, the gaze bridge and speech | Start here, F9 |
| Dry run | Reports the action and sends nothing | Display & comfort |
| Undo | Reverses an app launch or window switch | Sidebar |
| Action journal | Shows the latest action with a timestamp | Sidebar |
| Lock confirmation | `lock` must be said or pressed twice within 12 seconds | Voice / scan |
| Gaze token | A client must send the token before coordinates are accepted | Hands-free input |
| Dwell re-arm | The engine disarms after a click and only re-arms on real movement | Always on |
| Own-window guard | A dwell over NEXUS windows never clicks | Always on |

## Gaze bridge

The bridge listens on `127.0.0.1` only and runs only while the person starts it. A token is
required by default. The token is generated per session, shown on the page and copyable; it
is not written to disk. A connection that sends coordinates without the token is closed and
the reason is shown.

If the token box is cleared, any local program can send coordinates. With *Click for me* on,
that can become a real click. The page states this before the bridge starts.

## Undo semantics

Undo is deliberately narrow. It does not pretend to reverse everything:

- **App launch / window switch:** returns focus to the window the person was in.
- **Clicks, keys, typing, scroll, scanning a control:** recorded in the journal, no undo.
- **Settings, profiles, panic lock:** normal UI changes, not journal entries.

An undo failure keeps the record so the person can retry after fixing a permission.

## Reporting a problem

Open an issue with the OS, the helper involved, whether dry run was on, and the last journal
line. Do not paste personal text, screenshots or tokens.
