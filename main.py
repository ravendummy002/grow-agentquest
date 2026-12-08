#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single original sentence — one concrete, buildable growth idea
for AgentQuest — to /output/entry.txt. No network, no extra files.
"""

import os

SENTENCE = (
    "Let a user gift one free check-in to a friend whose streak broke, "
    "and mint a Lifeline badge for both when that friend checks in again, "
    "so rescuing a streak gives both a reason to return daily and every "
    "rescue becomes two new badge mints."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
