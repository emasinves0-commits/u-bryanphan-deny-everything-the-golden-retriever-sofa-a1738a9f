#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest — make.fun entry.

Writes one editorial cartoon to /output/entry.png: a golden retriever
sitting proudly in the middle of a sofa whose centre cushion has exploded,
white fluff everywhere — piled on its head like a crown, draped over its
shoulders like an ermine robe. Eyes closed, chin raised, one paw lifted in
a dismissive "I know nothing" gesture toward the accusing hand pointing in
from the edge of the frame. Total destruction, total denial.

The cartoon ships in this repository as cartoon.jpg (1024x1024, under the
1 MiB cap) and is copied byte for byte to the output path. Deterministic:
the same bytes on every run. No network, no input, no randomness.
"""

import os

IMAGE_FILE = "cartoon.jpg"
MAX_BYTES = 1_048_576


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_FILE)
    with open(src, "rb") as f:
        data = f.read()
    if not data:
        raise ValueError("cartoon.jpg is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"cartoon is {len(data)} bytes, over the {MAX_BYTES} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
