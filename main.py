#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

Writes one short line to entry.txt in the output directory: the text a
fridge would send its owner at 3am. Dry, slightly needy, and observant
about the shredded-cheese-by-the-handful habit it witnesses nightly.

The grader runs this with no network and no arguments. The output
directory comes from MAKEFUN_OUTPUT_DIR when set, and otherwise
defaults to /output, where the sealed gate scorer looks for entry.txt.
"""

import os
from pathlib import Path

MAX_CHARS = 160

# One line, under the 160-character gate limit. The timestamp and the
# "u up?" opener make it unmistakably a 3am text; the handfuls of
# shredded cheese eaten in the fridge light are the relatable habit;
# "pretend we'll cook tomorrow" is the needy little sting at the end.
LINE = (
    "3:07am. u up? rhetorical \u2014 you're eating shredded cheese "
    "by the handful in my light again. Third time tonight. "
    "At least pretend we'll cook tomorrow."
)


def main() -> None:
    assert 1 <= len(LINE.strip()) <= MAX_CHARS
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
