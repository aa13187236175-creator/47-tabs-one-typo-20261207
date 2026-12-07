#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

Entry for make.fun's "47 Tabs, One Typo" bounty.
"""

import os

LINE = "I opened 47 tabs because a typo is never just a typo — it could be a symptom, and tab 43 is a forum thread from 2011 titled 'is it the font'."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
