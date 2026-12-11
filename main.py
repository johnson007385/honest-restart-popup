"""Write the honest restart-popup line to /output/entry.txt.

Deterministic and stdlib-only: the same line on every run, no model
calls, no randomness, no clock.
"""

import os

LINE = (
    "Restart required: I waited for your unsaved doc, 47 tabs and a live "
    "screen-share to install new icons and break the printer. "
    "[Now] [Ambush me later]"
)


def main() -> None:
    # Gate guard: one line, 1-199 characters, never blank.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
