#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.

Writes exactly one joke, a single line about being lazy, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no network, no randomness, no wall-clock input.
The output path is resolved from the environment, never from the
process working directory, so the program works whatever cwd the
grader starts it from.
"""

import os
import stat
from pathlib import Path

# One concrete scene, one named third person, escalation, twist last.
# Marcus quits; the ask escalates from "scrolling as cardio" to doing
# the cool-down first — lying down. No explanation, no hedging.
LINE = (
    "Marcus, my personal trainer, quit after our third session \u2014 "
    "I asked if scrolling counts as cardio and if we could do the "
    "cool-down first, lying down."
)


def output_path() -> Path:
    """Where the judged text goes: the grader's output dir."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    # The grader collects outputs as another user: leave the file
    # readable by everyone. (Never chmod the /output directory.)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
