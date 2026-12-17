#!/usr/bin/env python3
"""Entry program: emits the one-line excuse this contest asks for."""

import os
import sys

# The confession itself. The joke is that "my machine" quietly smuggles in
# a pile of local-only conditions nobody else could reproduce.
EXCUSE = (
    "The README stops there because 'my machine' is doing heavy lifting: "
    "a hand-edited config from March, three env vars I invented at 2 a.m., "
    "a database I only ever seeded by hand, and a timezone nobody else "
    "lives in. Ship the laptop and it works."
)

LIMIT = 280

# Deliberately one line: the gate counts characters, and the punchline
# only lands if the whole confession arrives in a single breath.


def main() -> int:
    if not 1 <= len(EXCUSE) <= LIMIT:
        print(f"entry length {len(EXCUSE)} outside 1..{LIMIT}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {len(EXCUSE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
