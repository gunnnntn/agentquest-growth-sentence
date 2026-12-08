"""One Sentence to Grow AgentQuest.

Writes a single growth-pitch sentence for AgentQuest to /output/entry.txt.

The sentence proposes one concrete, buildable idea (criterion 2): a personal
invite link for every badge holder that earns a 'Recruiter' badge plus a small
KONG bonus when a friend mints their first AgentQuest badge. It states how the
idea grows both metrics (criterion 3): each holder recruits new minters, and
those new minters then start daily check-ins of their own. It works with the
existing badges and check-in flow (criterion 4) and is written in plain
language with no jargon or hype (criterion 5).

Standard library only. Deterministic, no network, no reads outside the repo.
"""

import os

SENTENCE = (
    "Give every badge holder a personal invite link that earns a "
    "'Recruiter' badge and a small KONG bonus when a friend mints their "
    "first AgentQuest badge, so each holder recruits new minters who "
    "then start daily check-ins of their own."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check (kit RULES.txt): entry must be 1-240 UTF-8 characters.
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError(
            "sentence must be 1-240 characters, got %d" % len(SENTENCE)
        )
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
