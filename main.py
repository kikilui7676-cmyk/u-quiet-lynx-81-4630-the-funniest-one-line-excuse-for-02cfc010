"""Write the late excuse entry to entry.txt."""

import os
from pathlib import Path

SCENE = "Sorry, a six-year-old traffic cop impounded my bike for speeding; "
PRICE = "freedom cost three grapes and a salute."


def entry_text() -> str:
    """Join the impound scene to its price."""
    return SCENE + PRICE


def main() -> None:
    """Write entry.txt under MAKEFUN_OUTPUT_DIR, else the cwd."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd())
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
