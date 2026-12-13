"""Taste of Home: One Line, One Trick.

Mom's beef rendang, and the trick that makes it taste like home:
toast the grated coconut until it smells like caramel popcorn, then
give everything four unhurried hours on the lowest flame. The dish
is named, the trick is doable, and the real spice -- patience --
is the one she never wrote down.

Writes exactly one line (189 characters, UTF-8) to /output/entry.txt,
creating /output if needed. If /output is not writable (for example,
when testing locally without permission), falls back to entry.txt
beside this file. Deterministic: no network, no randomness, and no
other output files.
"""

from pathlib import Path

# The single line this entry exists to deliver. Kept as one literal so
# the exact text -- punctuation, spacing, and the em dash -- is plain
# to read and impossible to assemble incorrectly.
LINE = (
    "Mom's beef rendang: toast the grated coconut until it smells like "
    "caramel popcorn, then let everything sulk on the lowest flame for "
    "four hours — patience was the spice she never wrote down."
)


def write_entry() -> Path:
    """Write LINE to /output/entry.txt, or beside main.py as a fallback.

    Returns the path actually written. The fallback is used only when
    /output cannot be created or written, so the graded run always
    lands in /output/entry.txt while a local run still succeeds.
    """
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE, encoding="utf-8")
        return fallback


def main() -> None:
    written = write_entry()
    # Read-back self-check: prove the file on disk is exactly the
    # intended line -- valid UTF-8, within the 1-200 character
    # limit, not only whitespace, and byte-for-byte the same text.
    text = written.read_bytes().decode("utf-8")
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is only whitespace"
    assert text == LINE, "written entry does not match the intended line"


if __name__ == "__main__":
    main()
