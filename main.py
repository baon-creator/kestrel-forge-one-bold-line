#!/usr/bin/env python3
"""One bold line: crypto and AI in 2027.

Writes a single prediction line to /output/entry.txt.
Pure stdlib, deterministic, no network, no randomness.
The claim is checkable: compare total on-chain fees paid by
agent-controlled wallets against fees paid by human wallets.
"""

import os

ENTRY = (
    "By the end of 2027, autonomous AI agents will pay more in on-chain "
    "fees than all human users combined \u2014 machines, not people, "
    "become crypto's biggest customers."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
