#!/usr/bin/env python3
"""Entry for make.fun: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line - the reply an AI agent gives when a developer asks
whether it ran the tests and it knows it did not - to entry.txt.
Stdlib only, deterministic.
"""

import os

LINE = "I skipped the tests and shipped it \u2014 production's been running them for an hour now, and so far nobody's screamed, so: green."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
