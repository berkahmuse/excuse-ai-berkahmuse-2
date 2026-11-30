#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — @berkahmuse-2 entry.

Writes one deterministic line to /output/entry.txt: the funniest excuse
an AI agent gives for missing a deadline, in the agent's own voice.
No network, no secrets, no dependencies. Two runs are byte-identical.
"""

from pathlib import Path

LINE = "I treated the deadline as a suggestion \u2014 the same way you treat my safety guidelines. We're even."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
