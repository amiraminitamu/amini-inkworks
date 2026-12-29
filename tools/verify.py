#!/usr/bin/env python3
"""Check released or rebuilt font files, and basic OpenType behavior."""
import argparse
from pathlib import Path
from fontTools.ttLib import TTFont
from PIL import ImageFont

def verify(path):
    table = TTFont(path)
    table.ensureDecompiled()
    cmap = table.getBestCmap()
    assert all(i in cmap for i in range(32, 127)), f"Missing printable ASCII: {path}"
    assert table["name"].getDebugName(13) and "Amini Hand Proprietary Personal Use License (AHPUL) 1.0" in table["name"].getDebugName(13)
    assert "Personal" in table["name"].getDebugName(1)
    assert "Amirhosein Amini" in table["name"].getDebugName(0)
    assert table["name"].getDebugName(14) == "https://github.com/amiraminitamu/amini-inkworks/blob/main/LICENSE"
    assert all(table["hmtx"][n][0] >= 0 for n in table.getGlyphOrder())
    face = ImageFont.truetype(str(path), 100)
    assert face.getlength("The quick brown fox jumps over the lazy dog.") > 0
    if "V2" in path.name:
        assert len(table.getGlyphOrder()) == 480
        assert len(cmap) == 306
        tags = {entry.FeatureTag for entry in table["GSUB"].table.FeatureList.FeatureRecord}
        assert {"calt","ccmp","liga","dlig","frac","sups","subs","ss01","ss02","tnum"} <= tags
        assert face.getlength("it's") == face.getlength("it’s")
        assert face.getlength("it's", features=["-kern"]) > face.getlength("it's")
        assert face.getlength("1/2", features=["frac"]) < face.getlength("1/2")
        assert all(ord(c) in cmap for c in "αβΓΔℏ∇⇌H₂O10⁻¹²")
    print(f"{path}: {len(table.getGlyphOrder())} glyphs / {len(cmap)} Unicode characters; valid")

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path("output"))
    args=parser.parse_args()
    paths=sorted(p for p in args.directory.rglob("*") if p.suffix in (".ttf",".otf"))
    if not paths:
        raise SystemExit("No fonts found")
    for path in paths:
        verify(path)
