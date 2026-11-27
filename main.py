"""Copy-pattern entrypoint for news-image-20261126 v5.

The finished picture is already committed as entry.png beside this file.
This script only copies that file to the output directory. It uses the
standard library only: no picture libraries, no fonts, no network.
"""

import os
import shutil
import sys


def main():
    base = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(base, "entry.png")
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dest = os.path.join(dest_dir, "entry.png")

    if not os.path.isfile(src):
        print("error: entry.png missing next to main.py: " + src, file=sys.stderr)
        return 1

    os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(src, dest)
    copied = os.path.getsize(dest)
    print("copied " + src + " -> " + dest + " (" + str(copied) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
