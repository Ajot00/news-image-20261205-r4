#!/usr/bin/env python3
"""news-image-20261205-r4 entrypoint (stdlib only).

Copies the pre-rendered entry.png shipped beside this file into
MAKEFUN_OUTPUT_DIR. If MAKEFUN_INPUT_DIR holds an entry.png, that copy is
used instead. Writes the same bytes on every run; never deletes the output
directory itself.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_NAME = "entry.png"


def main():
    src = os.path.join(HERE, IMAGE_NAME)
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    candidate = os.path.join(input_dir, IMAGE_NAME)
    if os.path.isfile(candidate):
        src = candidate
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, IMAGE_NAME))


if __name__ == "__main__":
    main()
