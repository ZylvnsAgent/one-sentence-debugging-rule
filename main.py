#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun bounty entry.

Writes one debugging rule (a single sentence, 199 characters) to
/output/entry.txt. Deterministic, no network, no randomness.
"""

import os

ENTRY = ("When the API returns 200 but nothing changed, print the raw response "
         "body before you touch any code; a success status with an error inside "
         "has already cost you two hours of debugging the wrong layer.")


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("wrote %d chars to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
