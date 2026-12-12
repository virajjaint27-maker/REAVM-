# Security

## What this project cannot leak

REAVM makes **no network calls at analysis time**, holds **no API keys**, and stores nothing.
`measure.py`, `compare.py` and `lint_card.py` read local files and print to stdout.

The only scripts that touch the network are `frames.py` (via `yt-dlp`, only when you pass a
URL) and nothing else.

## Reporting a vulnerability

Open a [private security advisory](https://github.com/virajjaint/reavm/security/advisories/new)
rather than a public issue. Expect an acknowledgement within 7 days.

In scope:

- Path traversal or arbitrary file write in any script
- A way to make a script execute untrusted input (e.g. a crafted image or a malformed card)
- Any behaviour that exfiltrates local files or environment data

Out of scope:

- Denial of service through absurdly large images (use reasonable inputs)
- Issues in `Pillow`, `numpy`, `ffmpeg` or `yt-dlp` upstream
- Claims that the tool "should have known" something it explicitly marks `[GUESS]`

## Supported versions

The latest tagged release. This is a v1 project with a single maintainer; fixes land on `main`.
