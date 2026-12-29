#!/usr/bin/env python3
"""Prepare grayscale handwriting-only inputs from the five original PDF scans.

The production scripts use exact pixel coordinates from the original pages.
The retained rectangles keep the original raster dimensions and every pixel used
for glyph extraction; unrelated stationery, scan branding, and metadata are omitted.
"""
from pathlib import Path
import argparse
import io
from PIL import Image
import fitz

# Rectangles are in the 1000px reference-page coordinates used in source.
# A few additional pixels of padding retain all the handwritten material.
CROP = {
    "Upper": (60, 164, 918, 974),
    "Punc": (0, 20, 928, 719),
    "Math": (0, 11, 900, 742),
    "Text": (0, 45, 1000, 981),
    "Text1": (0, 198, 1000, 1312),
}
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pdf_directory", type=Path)
    p.add_argument("--output", type=Path, default=Path("sources"))
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name, box in CROP.items():
        with fitz.open(args.pdf_directory / f"{name}.pdf") as pdf:
            zoom = 2.8 if name == "Upper" else 1.0
            pix = pdf[0].get_pixmap(matrix=fitz.Matrix(zoom, zoom))
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("L")
        ratio = img.width / 1000
        area = tuple(round(v * ratio) for v in box)
        clean = Image.new("L", img.size, 255)
        clean.paste(img.crop(area), area[:2])
        clean.save(args.output / f"{name}-full.png", optimize=True)
        print(f"{name}: {img.width} × {img.height} pixels")
if __name__ == "__main__":
    main()
