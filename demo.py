"""Blur every face in an image.

    python demo.py INPUT_IMAGE [OUTPUT_IMAGE]

Writes INPUT_blurred.png next to the input if no output path is given.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image

from facedetect.app import process
from facedetect.faces import detect_faces, load_face_detector


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1

    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_name(src.stem + "_blurred.png")

    detector = load_face_detector()
    try:
        faces = detect_faces(detector, src)
    finally:
        detector.close()

    image = np.asarray(Image.open(src).convert("RGB"))
    annotated, report = process(image, faces, "blur")
    Image.fromarray(np.asarray(annotated, dtype=np.uint8)).save(out)

    print(f"wrote {out}  {report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
