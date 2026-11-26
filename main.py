#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one razor-sharp excuse line to /output/entry.txt.
"""
import os

LINE = "Sorry, I have to skip \u2014 my calendar just filed a restraining order against this meeting."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
