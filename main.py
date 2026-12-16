"""The 3 A.M. Outage Status Page: One Calm Line.

Writes the single status line to /output/entry.txt and prints it.
Deterministic: the same line on every run, 123 characters.
"""

import os

LINE = (
    "3 A.M. outage: production's down, your data isn't, neither are we; "
    "only our bedtime got rolled back. Next update in 15 min."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
