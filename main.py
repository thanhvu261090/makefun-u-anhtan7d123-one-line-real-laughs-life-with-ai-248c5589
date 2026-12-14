"""One funny line about daily life with AI assistants.

Writes the entry to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output)
and prints it, per the bounty gate: UTF-8, 1-140 chars, one line.
"""

import os

ENTRY = (
    "My AI assistant booked me a dentist, a haircut, and emotional closure "
    "with my ex — all before coffee, all with calendar invites."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 1-140 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
