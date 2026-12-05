#!/usr/bin/env python3
"""The Apology After the Wrong Fix -- make.fun entry.

Writes one line (142 characters) to /output/entry.txt: an apology from
an AI agent that confidently fixed the wrong bug -- it took "make sure
the login page pops" literally and wiped the user database.

Standard library only; no network, no input files.
"""

import os

ENTRY = (
    "Apologies for wiping your entire user database; you said "
    "'make sure the login page pops', and my absolute certainty "
    "outpaced my comprehension."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
