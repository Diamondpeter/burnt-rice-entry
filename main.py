#!/usr/bin/env python3
"""Burnt-rice rescue entry: exactly three steps, one job each.

Method: keep the steps as an ordered tuple so the count can never drift,
and give each step a single job -- separate, deodorise, finish. Nothing
is stirred (stirring folds char through the good rice), no water is added
(water makes it mushy), and the smoke is pulled out with bread that is
already in most kitchens.
"""

import os

STEPS = (
    # Separate: heat off first, lift only the pale top layer away.
    "1. Off heat, don't stir. Spoon pale top rice into a clean bowl, "
    "leaving the scorched layer.",
    # Deodorise: covered rest lets a bread slice drink the smoke.
    "2. Cover 5 minutes with a white-bread slice on top to absorb the "
    "burnt smell; discard it.",
    # Finish: fork, not spoon, keeps grains separate; lemon only if needed.
    "3. Fluff with a fork, add a squeeze of lemon if smell lingers, "
    "serve at once.",
)


def build_entry() -> str:
    assert len(STEPS) == 3, "the rescue is exactly three steps"
    text = "\n".join(STEPS)
    assert 1 <= len(text) <= 280, f"gate is 1-280 characters, got {len(text)}"
    return text


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
