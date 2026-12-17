"""Bug Lines subject-line entry (bounty
u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b).

The line itself is a confession, so the script stays honest too: it writes
entry.txt into MAKEFUN_OUTPUT_DIR (fallback /output) and reports the
character count against the 108-117 band plus a stable sha256.
"""

import hashlib
import os

# The entry: one self-incriminating bug-report subject line, 116 chars.
ENTRY = (
    "Bug: I taught my speaker to order dog food when I say snacks, "
    "so my snack shelf now holds 4 unopened bags of kibble."
)

LENGTH_BAND = (108, 117)


def output_dir() -> str:
    """MAKEFUN_OUTPUT_DIR wins; /output is the fallback and is created."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    line = ENTRY  # exactly one subject line: no body, no signature, no extras
    n = len(line)
    lo, hi = LENGTH_BAND
    if not lo <= n <= hi:
        raise SystemExit("entry length %d outside band %d-%d" % (n, lo, hi))
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print("entry : " + line)
    print("chars : %d (band %d-%d)" % (n, lo, hi))
    print("sha256: " + digest)
    print("wrote : " + path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
