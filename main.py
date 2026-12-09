#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - make.fun bounty entry.

Writes one sentence to /output/entry.txt.
No network access, no reads outside this repository, fully deterministic.
"""

import os

SENTENCE = "Award a new badge at every 7-day check-in streak and show the next badge one day away on the profile, so each daily check-in visibly mints progress toward a badge."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
