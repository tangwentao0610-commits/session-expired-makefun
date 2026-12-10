"""Your Session Has Expired: The One-Line Version That Hurts entry.

Writes the single expired-session line to /output/entry.txt, where the
make.fun harness reads it for judging. The joke: you were logged out for
your security, and your unsaved work was set free.
"""

import os

LINE = (
    "Your session has expired — congratulations, you were logged out for "
    "your security, your unsaved work for its freedom; please log in again "
    "and start over."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "gate: entry.txt must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
