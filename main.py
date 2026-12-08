#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence, 221 characters -- to
/output/entry.txt. Pure standard library; no input, no network, fully
deterministic: the same sentence is written on every run.
"""

import os

SENTENCE = (
    "Make every badge a streak badge that visibly levels up after 7, 30, "
    "and 90 consecutive daily check-ins, so holders check in every day to "
    "reach the next tier and mint a new badge whenever they want a fresh "
    "streak to climb."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, gate is 1-240"
    assert text.strip(), "sentence must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
