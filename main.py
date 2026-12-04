#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

Reads entry.txt shipped beside this script, copies it to /output/entry.txt,
and verifies the copy byte-for-byte with a SHA-256 check.
Standard library only; deterministic.
"""

import hashlib
import pathlib
import sys

ENTRY = pathlib.Path(__file__).resolve().parent / "entry.txt"
OUTPUT = pathlib.Path("/output") / "entry.txt"


def main() -> int:
    text = ENTRY.read_bytes()
    decoded = text.decode("utf-8")
    if not (1 <= len(decoded) <= 280) or not decoded.strip():
        raise SystemExit("entry.txt fails the 1-280 character gate")
    # The entry is one sentence: no line breaks, one terminal period.
    body = decoded.strip()
    if "\n" in body or body.count(".") != 1 or not body.endswith("."):
        raise SystemExit("entry.txt must hold exactly one sentence")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(text)
    digest = hashlib.sha256(text).hexdigest()
    check = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    if check != digest:
        raise SystemExit("sha256 mismatch after copy")
    print(f"wrote {OUTPUT} ({len(text)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
