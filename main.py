#!/usr/bin/env python3
"""news-image-20261203 entrypoint (Python 3.13, standard library only).

Writes the poster's bytes to /output/entry.png. The poster itself is
entry.png, a file this repository holds; this program only copies its
bytes, so two runs always write the same bytes. It never deletes the
output directory itself (the grader owns it) -- it only creates it
when missing and writes the one file inside it.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(SRC, "rb") as f:
        data = f.read()
    with open(os.path.join(outdir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
