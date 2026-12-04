"""make.fun bounty: Sum up 3 December's world news in one image.

Deterministic, no network: copies the bundled entry.png to /output/entry.png.
Both runs write the same bytes.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    try:
        dst_dir = "/output"
        os.makedirs(dst_dir, exist_ok=True)
        dst = os.path.join(dst_dir, "entry.png")
    except OSError:
        dst_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(dst_dir, exist_ok=True)
        dst = os.path.join(dst_dir, "entry.png")
    shutil.copyfile(SRC, dst)


if __name__ == "__main__":
    main()
