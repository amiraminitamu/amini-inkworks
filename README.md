# Amini Inkworks

**Amini Hand — from real ink to an expressive digital typeface.**

Amini Hand is a personal semi-cursive handwriting family designed from Amir Amini's own pen-and-paper samples. Its vector outlines keep the long ascenders, sweeping descenders, irregular letterforms, and natural variation of the original writing. The project includes both editions, original handwriting-derived raster sources, production code, and a reproducible OpenType build pipeline.

![Amini Hand V2 specimen including original-versus-refined spacing, handwriting samples, and scientific notation](specimens/Amini-Hand-V2-Specimen.png)

## Download

| Edition | TrueType | OpenType |
| --- | --- | --- |
| **Amini Hand V2 (recommended)** | [TTF](fonts/v2/Amini-Hand-V2.ttf) | [OTF](fonts/v2/Amini-Hand-V2.otf) |
| Amini Hand V1 | [TTF](fonts/v1/Amini-Hand.ttf) | [OTF](fonts/v1/Amini-Hand.otf) |

Open the font file and select **Install** on Windows or macOS. Install either TTF or OTF, not both for the same edition. The two editions have distinct font family names and can coexist.

## Why V2?

- 480 glyphs across 306 Unicode characters (v1: 255 glyphs across 190 characters).
- Five forms of every lowercase letter; contextual substitutions and source-derived ligatures.
- Optical kerning, including 141,304 computed pair adjustments; substantially tighter apostrophe spacing in contractions.
- Extended Latin characters, uppercase and lowercase Greek, arithmetic and chemistry notation.
- OpenType features for optional alternates, character composition and accent positioning, tabular figures, superscripts, subscripts and fractions.
- Separate TrueType and CFF OpenType binaries.

The advanced features work in applications with appropriate OpenType shaping support. The font includes many scientific characters, although it is not a complete math typesetting font.

## Repository layout

    fonts/          Installable v1 and v2 TTF/OTF binaries
    sources/        Handwriting-derived production scans
    src/            Complete versioned tracing and OpenType build scripts
    tools/          Source preparation and validation
    specimens/      Actual rendered examples and version comparison
    docs/           Production notes and limitations

## Rebuild from source

The included lossless grayscale source scans are ready to use. Tested on Linux with Python 3.12.

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    make all

Or run **python src/build_v1.py** and **python src/build_v2.py** from the project root. Built fonts and specimens are written to output/; diagnostic images are written to work/.

The specimen renderers use DejaVu Sans and DejaVu Sans Bold for the accompanying labels. On non-Linux systems, set AMINI_UI_FONT and AMINI_UI_FONT_BOLD to local font file paths. Pillow must have RAQM support for the shaping QA.

To validate the shipped binaries without rebuilding:

    python tools/verify.py --directory fonts

See [production notes](docs/production.md) and the [source scan inventory](sources/README.md).

## Licensing

- **Font software, outlines and handwriting source images:** [SIL Open Font License 1.1](OFL.txt).
- **Python production code and build tooling:** [MIT License](LICENSE-MIT).

Copyright © 2026 Amir Amini. The font is based on his own handwriting.
