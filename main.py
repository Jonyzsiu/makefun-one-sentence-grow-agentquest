#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
a streak badge that levels up weekly, plus a rare badge unlocked by
inviting a friend who completes their first check-in.
"""

import os

ENTRY = (
    "Give every daily check-in a streak badge that levels up weekly, "
    "and let holders unlock a rare badge by inviting a friend who finishes "
    "their first check-in, so streaks pull people back daily and invites "
    "turn check-ins into new mints."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
