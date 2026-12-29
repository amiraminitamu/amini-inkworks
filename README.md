# Amini Inkworks

**Amini Hand — from real ink to an expressive digital typeface.**

Amini Hand is a personal semi-cursive handwriting family designed from Amir Amini's own pen-and-paper samples. Its vector outlines keep the long ascenders, sweeping descenders, irregular letterforms, and natural variation of the original writing. The project includes both editions, original handwriting-derived raster sources, production code, and a reproducible OpenType build pipeline.

## Creation and AI disclosure

- **Original handwriting and creative direction:** Amir Amini.
- **AI-assisted typeface development and implementation:** OpenAI **GPT-6.2 (ChatGPT)**, which processed the supplied handwriting scans, traced vector glyphs, implemented OpenType layout, built the font binaries, and performed rendering and validation tests.
- Some alternate glyphs and extended symbols were constructed from the original handwriting strokes rather than independently handwritten. This is a digital typeface, not a record of the author's actual handwritten words.

This is an independent project developed with an OpenAI model; it is not an official OpenAI product and does not imply sponsorship or endorsement by OpenAI.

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

## Legal cautions and responsible use

Amini Hand reproduces characteristics of Amirhosein Amini's own handwriting. **You may not use this font to impersonate Amir Amini, forge or simulate his signature with deceptive intent, falsely attribute correspondence to him, or misrepresent his identity, consent, authorization, approval, or statements.** Text rendered with this font is digitally typeset, not evidence that Amir Amini or anyone else personally wrote, signed, approved, or authenticated the text. The publication and licensing of this font do not constitute permission to impersonate Amir Amini or act on his behalf.

- Do not use the font to fabricate letters, academic documents, legal or financial records, signed agreements, or other material purportedly written, signed, or authorized by Amir Amini, without his explicit permission.
- Any unauthorized impersonation, forgery, falsification, fraud, or misleading attribution is expressly disavowed. Users are responsible for their own conduct and any consequences under applicable law.
- Do not imply that the author, OpenAI, or any other person or organization endorses or is affiliated with a document simply because this typeface is used.
- Users are responsible for ensuring that their use complies with applicable laws and that they have any necessary permissions for the content and context in which the font is used.
- The font software and production code are provided **as is**, subject to the warranty disclaimers and limitations of liability in their respective licenses and applicable law. No guarantee is made regarding fitness for any particular purpose, compatibility, or authenticity verification.

These cautions are responsible-use guidance and explanatory notices. They do not modify the SIL Open Font License or MIT License, impose additional license conditions, or restrict rights granted by either license. The actual license texts govern the licensed materials.

## Licensing

- **Font software, outlines and handwriting source images:** [SIL Open Font License 1.1](OFL.txt).
- **Python production code and build tooling:** [MIT License](LICENSE-MIT).

Copyright © 2026 Amir Amini. The font is based on his own handwriting.
