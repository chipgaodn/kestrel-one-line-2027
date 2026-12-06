"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI
in 2027: AI agents will collectively hold one million Bitcoin by
2027, and the first agent to sell will be the one trained on every
crash since 2011. The angle is ownership, not trading: the agents
stop being market participants and become holders, and the punch
is that the seller is the model that learned the most from the
bear markets — the one you'd expect to hold the longest.

Python 3 standard library only. Deterministic: the same bytes on
every run.
"""

LINE = (
    "In 2027 AI agents will hold 1,000,000 Bitcoin between them "
    "\u2014 and the first to sell will be the one trained on every "
    "crash since 2011."
)


import hashlib
import os
import sys


def resolve_output_path():
    """Output dir from MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 180:
        print(f"error: line is {len(LINE)} characters, must be 1-180",
              file=sys.stderr)
        sys.exit(1)
    if LINE != LINE.strip() or "\n" in LINE:
        print("error: line must be a single non-blank line",
              file=sys.stderr)
        sys.exit(1)

    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Confirmation: read the file back and verify it holds exactly the
    # line we meant to write, then report its sha256 so any later run
    # can be checked byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != (LINE + "\n").encode("utf-8"):
        print("error: entry.txt does not match the intended line",
              file=sys.stderr)
        sys.exit(1)
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(LINE)} characters to {path}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
