"""make.fun bounty entry: Sum up 5 December's world news in one image.

Copies the pre-built infographic (entry.png, in the same directory as
this file) to /output/entry.png. Deterministic: byte-identical output
on every run (a plain file copy, no timestamps, no randomness).
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
