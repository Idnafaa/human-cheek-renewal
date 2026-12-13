"""A disappointed customer's verdict on the human body.

The body ships with a cheek that, once bitten, swells into the bite
zone and gets re-bitten at every meal. This module writes that
one-sentence review, star rating last, to ``entry.txt`` wherever the
harness asks for output.
"""

import os
from pathlib import Path

# The joke in its three moves: name the defect, spring the loop,
# then let the subscription line carry the two-star rating.
MOVES = [
    "Design flaw: bite your cheek once, ",
    "it swells into the bite zone, and every meal ",
    "renews the injury like a subscription: ★★☆☆☆",
]

# Environment keys naming the output folder, most specific first.
KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")


def compose() -> str:
    """Join the moves into the single sentence being judged."""
    return "".join(MOVES)


def locate() -> Path:
    """Resolve the output folder, falling back to /output."""
    for key in KEYS:
        if os.environ.get(key):
            return Path(os.environ[key])
    return Path("/output")


def run() -> Path:
    """Write the review line and report where it landed."""
    folder = locate()
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(compose() + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    run()
