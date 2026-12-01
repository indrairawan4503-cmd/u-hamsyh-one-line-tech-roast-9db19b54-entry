#!/usr/bin/env python3
"""One-Line Tech Roast (variant B: CAPTCHA) — writes one roast line to
/output/entry.txt, then best-effort copies it to the repo root as entry.txt.

Deterministic: the same fixed line every run, stdlib only.
"""

import os
import shutil

LINE = (
    "I clicked every traffic light to prove I'm human, "
    "and the checkbox sent me back for more \u2014 "
    "the machine that can't even drive is judging my humanity."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Best-effort local copy only: the grader sandbox mounts the repo
    # read-only, so this must never crash the run.
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(here, "entry.txt"))
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
