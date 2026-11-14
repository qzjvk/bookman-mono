# Bookman Mono

A monospaced version of **URW Bookman Light**, for terminals and editors.

It is a modified version of URW Bookman Light from the
[URW++ base35 fonts](https://github.com/ArtifexSoftware/urw-base35-fonts).
Glyphs were scaled and centred to a fixed cell width using
[monospacifier](https://github.com/cpitclaudel/monospacifier), with the cell
width taken from DejaVu Sans Mono (1233 units on a 2048 em). The result was then
patched so fontconfig and font pickers treat it as monospace.

Expect compromises: wide letters (m, w, M, W) are compressed and narrow ones
(i, l, j) float in their cells. This is not a hand-drawn monospace design.

## Install (Linux)

    cp BookmanMono-Light.ttf ~/.local/share/fonts/
    fc-cache -f

Family name to select: `Bookman Mono monospacified for DejaVu Sans Mono`

## Rebuild from source

    ./scripts/build.sh

Needs `fontforge`, `git`, `python3` and `fonttools`. `scripts/patch_monospacifier.py`
applies a Python 3 fix to monospacifier (its `set_width` assigned floats to
FontForge glyph properties).

## License

Because this is a modified version of URW Bookman, it is distributed under the
**GNU Affero General Public License v3** (see `COPYING`) with the PS/PDF font
exception (see `LICENSE`), same as the original.

Original copyright: 2015 URW Software; 2013, 2014 (URW)++ Design & Development.

Modifications: scaled/centred to monospace, renamed, flags patched. Not
affiliated with or endorsed by URW++. monospacifier is a separate project with
its own license and is not included here.
