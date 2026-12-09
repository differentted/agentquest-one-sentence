#!/usr/bin/env python3
"""One-sentence growth idea for AgentQuest, for make.fun.

Writes exactly one original sentence to /output/entry.txt (and prints
it once): a concrete, buildable idea tied to the badge and daily
check-in loop, so each badge mint causes the next mint.
"""

import os

SENTENCE = (
    "Give every badge holder a one-tap invite link that mints a matching "
    "pair badge for both holder and friend the moment the friend checks "
    "in, so each mint creates the next mint and both holders gain a "
    "reason to return tomorrow."
)


def main():
    # The gate accepts 1 to 240 characters; refuse to emit an entry
    # that cannot pass it rather than submitting an invalid file.
    if not 1 <= len(SENTENCE) <= 240:
        raise SystemExit("sentence must be 1-240 characters")
    print(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
