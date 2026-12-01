"""The Dinner Table Argument Line — Make Fun entry (Akun 1, @walta-exchange).

Writes one sharp, funny sentence arguing an unpopular food opinion
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Gate (from the kit RULES.txt): the file must be UTF-8 text of 1 to 180
characters, a single line, a single sentence stating an unpopular food
opinion. This entry is 118 characters / 20 words / 1 line.

Pure standard library; no network, no secrets, no input files.
"""

import os

LINE = (
    "Thanksgiving turkey is just dry chicken cosplaying as a centerpiece, "
    "and we all pretend the gravy is a rescue mission."
)


def main() -> None:
    # Self-check against the published gate before writing anything.
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.count(".") == 1, "entry must be a single sentence"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write (never atomic mkstemp + os.replace: that leaves mode 0600).
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
