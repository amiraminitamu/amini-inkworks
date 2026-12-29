# Amini Inkworks

**Amini Hand — from real ink to an expressive digital typeface.**

Amini Hand is a personal semi-cursive handwriting family designed from Amir Amini's own pen-and-paper samples. Its vector outlines keep the long ascenders, sweeping descenders, irregular letterforms, and natural variation of the original writing. The project includes both editions, original handwriting-derived raster sources, production code, and a reproducible OpenType build pipeline.

## Creation and AI disclosure

- **Original handwriting and creative direction:** Amir Amini.
- **AI-assisted typeface development and implementation:** OpenAI **GPT-6.2 (ChatGPT)**, which processed the supplied handwriting scans, traced vector glyphs, implemented OpenType layout, built the font binaries, and performed rendering and validation tests.
- Some alternate glyphs and extended symbols were constructed from the original handwriting strokes rather than independently handwritten. This is a digital typeface, not a record of the author's actual handwritten words.

This is an independent project developed with an OpenAI model; it is not an official OpenAI product and does not imply sponsorship or endorsement by OpenAI.

![Amini Hand V2 specimen including original-versus-refined spacing, handwriting samples, and scientific notation](specimens/Amini-Hand-V2-Specimen.png)

## License at a glance

**Proprietary — private personal use only.** The current Personal editions are distributed under the [Amini Hand Proprietary Personal Use License (AHPUL) 1.0](LICENSE), written for Amirhosein Amini (Amir Amini). All other uses require his express prior written permission. Do not download or use the proprietary editions unless you accept these terms.

- Permitted: private, noncommercial personal notes, diaries and personal correspondence.
- Prior permission required: any commercial, professional, institutional or public use; journal articles, preprints, dissertations, posters, presentations, books, public websites, social media, and other published materials, even when unpaid.
- No redistribution of the proprietary font files or handwriting sources, sublicensing, public embedding, modification, or use to train another font without prior written permission.
- Never use the font to impersonate Amirhosein Amini, forge his signature, falsely attribute documents to him or misrepresent his authorization.

This is a proprietary release, **not an open-source or open-font release**. Permission requests may be directed to the repository owner through his [GitHub profile](https://github.com/amiraminitamu).

## Download

| Edition | TrueType | OpenType |
| --- | --- | --- |
| **Amini Hand V2.1 Personal (recommended)** | [TTF](fonts/v2/Amini-Hand-V2-Personal.ttf) | [OTF](fonts/v2/Amini-Hand-V2-Personal.otf) |
| Amini Hand V1.1 Personal | [TTF](fonts/v1/Amini-Hand-Personal.ttf) | [OTF](fonts/v1/Amini-Hand-Personal.otf) |

Open the font file and select **Install** on Windows or macOS. Install either TTF or OTF, not both for the same edition. The two Personal editions have distinct font family names and can coexist with each other and the earlier releases. The new version numbers identify the proprietary distribution, not changes to glyph shapes or typography.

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

The production code is published separately under MIT. The included handwriting source artwork, resulting proprietary font binaries, and specimens are governed by AHPUL 1.0. Rebuilding or modifying the proprietary Font Materials requires the owner’s prior written permission. The instructions below are for authorized builds.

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

Amini Hand reproduces characteristics of Amirhosein Amini's own handwriting. **You may not use this font to impersonate Amirhosein Amini, forge or simulate his signature with deceptive intent, falsely attribute correspondence to him, or misrepresent his identity, consent, authorization, approval, or statements.** Text rendered with this font is digitally typeset, not evidence that Amirhosein Amini or anyone else personally wrote, signed, approved, or authenticated the text. The publication and licensing of this font do not constitute permission to impersonate Amirhosein Amini or act on his behalf.

- Do not use the font to fabricate letters, academic documents, legal or financial records, signed agreements, or other material purportedly written, signed, or authorized by Amirhosein Amini, without his explicit permission.
- Any unauthorized impersonation, forgery, falsification, fraud, or misleading attribution is expressly disavowed. Users are responsible for their own conduct and any consequences under applicable law.
- Do not imply that the author, OpenAI, or any other person or organization endorses or is affiliated with a document simply because this typeface is used.
- Users are responsible for ensuring that their use complies with applicable laws and that they have any necessary permissions for the content and context in which the font is used.
- The font software and production code are provided **as is**, subject to the warranty disclaimers and limitations of liability in their respective licenses and applicable law. No guarantee is made regarding fitness for any particular purpose, compatibility, or authenticity verification.

These cautions form part of the permitted-use conditions for the current proprietary editions as set out in AHPUL 1.0. They do not cancel permissions validly granted under prior licenses or override the applicable law.

## Licensing and ownership

- **Current proprietary font editions, outlines, handwriting source artwork and specimens:** [Amini Hand Proprietary Personal Use License (AHPUL) 1.0](LICENSE).
- **Python production code and build tooling only:** [MIT License](LICENSE-MIT). The MIT license does not license the proprietary font materials.

Copyright © 2026 Amirhosein Amini (Amir Amini). All rights reserved in the proprietary releases except as expressly granted in AHPUL 1.0.

### Earlier releases

Versions 1.0 and 2.0 were previously made available under SIL Open Font License 1.1. This change is prospective: lawful recipients of the earlier editions retain the rights granted by their existing licenses. The Personal editions (1.1 and 2.1) identify a separate proprietary distribution; they do not revoke the earlier licenses or create exclusivity over material already validly licensed under them. Hosting-platform terms and applicable law also remain in effect.
