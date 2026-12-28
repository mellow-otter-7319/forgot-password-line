#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""I set it to my ex Dana's birthday at 2:13 a.m. so I'd never forget

Deterministic, offline, standard library only. Writes the one-line
entry to /output/entry.txt, honouring MAKEFUN_OUTPUT_DIR, falling
back to ./output locally.
"""

import os
from pathlib import Path

LINE = "I changed it at 2:13 a.m. to my ex Dana's birthday so I'd never forget, and now the login screen is the only thing still asking about her."
LIMIT = 140


def main() -> None:
    assert 1 <= len(LINE) + 1 <= LIMIT, len(LINE)
    assert "\n" not in LINE
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("output")])
    for base in candidates:
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            print(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
