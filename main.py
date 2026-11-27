#!/usr/bin/env python3
"""Graded program for news-image-20261126.

Copies the finished front page (entry.png, drawn by build_image.py)
byte for byte to the output directory. Standard library only, no
network, deterministic: two runs write identical bytes.
"""

import hashlib
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


if not os.path.isfile(SRC):
    raise SystemExit(f"missing entry image: {SRC}")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
shutil.copyfile(SRC, OUT)
if sha256(SRC) != sha256(OUT):
    raise SystemExit("copy mismatch: output bytes differ from entry.png")
print("wrote", OUT)
