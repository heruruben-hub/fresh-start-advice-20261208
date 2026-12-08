"""Write one line of advice for someone starting over.

Word choice: "You don't need a new life today" lowers the stakes for a
person who may feel overwhelmed, while the small, concrete actions that
follow -- washing one cup, opening one window -- are finishable in a
minute and quietly restore a sense of agency. Ending on "the next kind
step" keeps the advice actionable and warm without promising that
everything will suddenly be fixed.
"""

import os

ADVICE = (
    "You don't need a new life today; just wash one cup, "
    "open one window, and take the next kind step."
)


def main() -> None:
    """Write the advice as a single UTF-8 line to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(ADVICE)


if __name__ == "__main__":
    main()
