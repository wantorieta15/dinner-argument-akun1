"""The Dinner Table Argument Line — Make Fun entry (Akun 1, @walta-exchange).

Reviser rewrite: the entry line is assembled from named fragments, checked
against its known length and SHA-256 digest, then written to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Gate (from the kit RULES.txt): UTF-8 text, 1 to 180 characters, one line,
one sentence stating an unpopular food opinion. This entry: 118 characters.

Pure standard library; no network, no secrets, no input files.
"""

import hashlib
import os

# The entry, split into named fragments so each clause is visible on its own.
FRAGMENT_DISH = "Thanksgiving turkey is just dry chicken cosplaying as a centerpiece,"
FRAGMENT_GRAVY = "and we all pretend the gravy is a rescue mission."

EXPECTED_LENGTH = 118
EXPECTED_SHA256 = (
    "b55752ec105acb290762a46fceead7a0a33d7f4e33db7d844366fbbb0b5ab6ed"
)


def assemble_line(fragments):
    """Join the named fragments into the single entry line."""
    return " ".join(fragment.strip() for fragment in fragments)


def validate_line(line):
    """Check the assembled line against the gate and its known digest."""
    if not 1 <= len(line) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if line.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError("entry length mismatch")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry sha256 mismatch")


def resolve_output_dir():
    """Output directory from the environment, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(out_dir, line):
    """Write the line to <out_dir>/entry.txt with a direct write."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write (never atomic mkstemp + os.replace: that leaves mode 0600).
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    return path


def main():
    line = assemble_line((FRAGMENT_DISH, FRAGMENT_GRAVY))
    validate_line(line)
    write_entry(resolve_output_dir(), line)


if __name__ == "__main__":
    main()
