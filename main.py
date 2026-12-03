#!/usr/bin/env python3
"""Entry program for the Cutest Kitten Picture Showdown bounty.

The picture itself ships in this repository as kitten.png. Running this
script places a byte-identical copy at /output/entry.png, creating the
output directory when it does not exist yet. Pure standard library.
"""

import os
import shutil


def emit_picture() -> str:
    """Copy the bundled kitten picture into /output and return its path."""
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(repo_dir, "kitten.png")
    target_dir = "/output"
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    byte_count = os.path.getsize(source)
    if byte_count > 1_048_576:
        raise ValueError(f"kitten.png is {byte_count} bytes, over the 1 MiB cap")
    shutil.copyfile(source, target)
    print(f"entry.png written ({byte_count} bytes)")
    return target


if __name__ == "__main__":
    emit_picture()
