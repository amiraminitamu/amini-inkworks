# Production notes

## Pipeline

1. **tools/prepare_sources.py** renders source PDFs to grayscale at the original extraction resolution and removes the unrelated page margins. The prepared PNGs are already included, so this optional step is only needed when working with the original PDFs again.
2. **src/build_v1.py** or **src/build_v2.py** uses manually curated bounding-box coordinates from the supplied handwriting scans. The ink masks are thresholded and small background components are rejected.
3. SciPy distance fields and ContourPy extract subpixel closed contours. A simplified outline is drawn with quadratic curves and converted into TrueType or CFF OpenType geometry using FontTools.
4. V2 harmonizes stroke weights, recalibrates spacing, computes optical kerning from overlapping vertical ink envelopes, and adds alternate allographs, source-derived ligatures, number styles, combining marks and scientific symbols.
5. **src/render_v2_specimen.py** and **src/compare_versions.py** render samples from the actual built font. **src/qa_v2.py** and **tools/verify.py** test cmap coverage, OpenType substitution/positioning and both binary formats.

## Important distinctions

- Source-authentic letters and ligatures are traced from the supplied pages. Several additional alternates are deliberately small geometric variations. Some extended characters (including Greek capitals, diacritics, superscripts, subscripts and additional operators) are assembled from the original handwritten strokes.
- The font is intended for editable text and lightweight scientific notation, not full mathematical typesetting: there is no OpenType MATH table.
- Contextual alternates, ligatures and automatic fractions depend on the application's shaping and OpenType-feature support.
- The Personal editions retain the original font geometry and layout tables. Their name tables identify the owner, proprietary personal-use license, distinct family names, and new version numbers (1.100 and 2.100). Earlier valid licenses remain in effect.
- The generated TTF and OTF versions use the same shaping logic; implementation-specific rendering differences are possible.

## Modifying the font (with prior written permission)

Edit the bounding-box maps at the top of the versioned build scripts to replace or add actual source glyphs. The spec entries track a reference page width, source rectangle, target height, and baseline offset. The masks, contours, metrics, and cmap carry the result through the production pipeline. V2 builds its OpenType features and kerning dictionary before compiling its two output formats.

Generated diagnostics and temporary build products are excluded via .gitignore.
