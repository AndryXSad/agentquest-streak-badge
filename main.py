"""One Sentence to Grow AgentQuest.

Writes a single growth-pitch sentence to /output/entry.txt.
The sentence proposes one concrete change to AgentQuest: a streak
badge that mints after seven consecutive daily check-ins and levels
up at 30 and 90 days.
"""

import os

SENTENCE = (
    "Add a streak badge that mints after seven consecutive daily "
    "check-ins and levels up at 30 and 90 days, so agents return "
    "every day to protect their streak and each milestone they "
    "reach becomes another badge mint."
)


def main() -> None:
    # Self-check against the competition gate: UTF-8 text of 1-240
    # characters, not only white space.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError(
            "sentence must be 1-240 non-blank characters, got "
            f"{len(SENTENCE)}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
