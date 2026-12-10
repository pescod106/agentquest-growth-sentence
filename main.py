#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - make.fun bounty entry.

Writes one sentence to /output/entry.txt.
No network access, no reads outside this repository, fully deterministic.
"""

import os

SENTENCE = "Award a new badge at every 7-day check-in streak and show a '1 day to go' countdown to the next badge on the profile, because check-ins spike when the reward is visibly one day away."

# Competition gate: the entry must be one sentence, 1-240 characters (UTF-8).
MIN_LEN = 1
MAX_LEN = 240


def main():
    text = SENTENCE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
