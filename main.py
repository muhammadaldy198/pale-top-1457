"""Write a three-step burnt-rice rescue to the entry file.

Never stir, or the char spreads. Lift only the pale top layer,
let a damp towel under the lid pull the burnt smell out, then
fluff with a fork so the grains stay separate.
"""

import os

STEPS = [
    "1. Off the heat. Don't stir: lift the pale top rice into a warm bowl, leaving the scorched layer behind.",
    "2. Lay a clean damp towel over the bowl, lid on, rest 5 minutes to pull out the burnt smell.",
    "3. Fluff gently with a fork, discard any dark grains, serve.",
]
# 258 characters, exactly three steps: inside the 280 cap.
CARD = "\n".join(STEPS)


def main() -> None:
    """Write the three steps, with no trailing newline."""
    # Both grader runs must write identical bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(CARD)


if __name__ == "__main__":
    main()
