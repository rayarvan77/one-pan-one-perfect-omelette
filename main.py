#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Deterministic: no randomness, no network, no clock.
"""

ENTRY = (
    "THE GOLDEN 3-EGG OMELETTE\n"
    "\n"
    "You need: 3 large eggs, 1 tbsp butter, 2 tbsp grated cheddar, "
    "2 tbsp diced ham, 1 tbsp chopped chives, salt and pepper.\n"
    "\n"
    "1. Beat the eggs with a pinch of salt for 30 seconds until just mixed. "
    "2. Melt butter in an 8-inch nonstick pan over medium heat until it foams, "
    "about 1 minute. "
    "3. Pour in the eggs, stir gently with a spatula for 20 seconds, "
    "then let set 30 seconds. "
    "4. Sprinkle cheese, ham and chives over one half, fold, "
    "and slide onto a plate after 20 more seconds.\n"
    "\n"
    "Variations: mushroom and Swiss with a pinch of thyme; "
    "spinach and feta with a squeeze of lemon.\n"
    "\n"
    "Tips: never whisk in milk, it turns rubbery; "
    "pull the pan off the heat while the top is still glossy; "
    "rest 30 seconds before cutting so it stays fluffy."
)


def main() -> None:
    import os

    # Self-check against the published gate: 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local development fallback: the grading sandbox provides /output.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
