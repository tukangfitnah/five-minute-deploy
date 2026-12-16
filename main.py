# SPDX-License-Identifier: 0BSD
"""Write one calm 3 a.m. outage status line to entry.txt.

Intent: reassure customers about billing, name a human fixing it,
and promise the next update time -- all in a single breath.
"""

import os
from pathlib import Path

LINE = (
    "03:12 status: we're down, nobody charged twice, and Dana is rolling "
    "back her 'five-minute' deploy from her sister's wedding (next 03:30)."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
