"""Your Houseplant's One-Line Review of You.

A one-line performance review written by the houseplant, about its owner.
Writes the entry text to the output location the grader expects.
"""

import os
import sys

ENTRY_TEXT = (
    'Q3 Review \u2014 You: Needs Improvement. Watered "whenever," '
    "sunlight rationed like office coffee, and I still outlived "
    "your last three hobbies. HR has been notified."
)

MAX_LENGTH = 199


def _target_path():
    """Resolve where entry.txt goes, in grader priority order."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    return os.path.join("/output", "entry.txt")


def _write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")


def _check_length():
    """The bounty caps the line at 199 characters; refuse to emit more."""
    size = len(ENTRY_TEXT)
    if size > MAX_LENGTH:
        print(f"entry too long: {size} chars (max {MAX_LENGTH})", file=sys.stderr)
        return False
    return True


def main():
    if not _check_length():
        return 1
    try:
        destination = _target_path()
    except Exception:
        destination = os.path.join(os.getcwd(), "entry.txt")
    try:
        _write_entry(destination)
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        _write_entry(fallback)
        destination = fallback
    print(ENTRY_TEXT)
    print(f"wrote {destination}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
