#!/usr/bin/env python3
"""Rapid BTC Call Sprint — write one Bitcoin price call to /output/entry.txt.

Stdlib only, deterministic, no network. The entry is a fixed string:
the winning variant from the self-judge in BENCHMARK.md.
"""

import os

ENTRY = (
    "Bitcoin breaks $40,000 this week \u2014 the crash flushed leverage, "
    "but the bounce buyers are already spent and sellers own the tape."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
