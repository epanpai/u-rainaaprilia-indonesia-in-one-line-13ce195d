# Indonesia in One Line — entry program (program/v1)
#
# Writes a single line (<=280 chars) promoting Indonesia to the world
# to /output/entry.txt. Deterministic: one constant string, no network,
# no randomness, stdlib only.
#
# Revision note (v2): added a subject self-check tying the entry to the
# judge's brief — the line must name a concrete Indonesian place and food
# (Padang / rendang) and carry the booking impulse ("flights"), so a
# silent edit that drops any of them fails loudly instead of shipping a
# generic line.

import os
import sys
import tempfile

ENTRY = (
    "In Padang, one spoonful of rendang \u2014 beef slow-cooked in coconut "
    "and chili until it falls apart \u2014 and you'll be checking flights "
    "back before you've finished chewing."
)

# Judge-brief anchors: concrete place + concrete food + booking impulse.
REQUIRED_MARKERS = ("Padang", "rendang", "flights")


def check_entry(text: str) -> None:
    """Gate self-check plus subject self-check against the judge brief."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} out of range (1-280)")
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if not text.startswith("In Padang"):
        raise ValueError("entry must open on its concrete place (Padang)")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError(f"entry lost required marker: {marker!r}")
    if len(encoded) > 280:
        raise ValueError(f"entry is {len(encoded)} bytes, over the 280 cap")


def write_entry(text: str, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    encoded = text.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(encoded)
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    with open(out_path, "rb") as f:
        written = f.read()
    if written != encoded:
        raise ValueError("written bytes differ from entry")
    return out_path


def main() -> int:
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = write_entry(ENTRY, out_dir)
    print(f"entry: {ENTRY}")
    print(f"chars: {len(ENTRY)}  bytes: {len(ENTRY.encode('utf-8'))}")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
