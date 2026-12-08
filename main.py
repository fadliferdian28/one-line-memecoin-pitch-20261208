"""One-Line Memecoin Pitch entry.

Reads the pitch from entry.txt next to this file, checks the gate
(valid UTF-8 text of 1 to 160 characters, not only whitespace), and
writes those exact bytes to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Stdlib only.
"""

import hashlib
import os
import sys
from pathlib import Path

MAX_CHARS = 160


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        data = source.read_bytes()
    except OSError as exc:
        return fail(f"cannot read {source}: {exc}")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return fail("entry.txt is not valid UTF-8")
    if not 1 <= len(text) <= MAX_CHARS:
        return fail(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}")
    if not text.strip():
        return fail("entry is only whitespace")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    if dest.resolve() == source.resolve():
        return fail("output path is the same file as the source")
    dest.write_bytes(data)
    written = dest.read_bytes()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        return fail("written file does not match entry.txt")
    print(f"wrote {dest} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
