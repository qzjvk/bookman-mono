"""Make the generated TTF register as monospace (fixes font pickers that hide
fonts without the fixed-pitch flags) and normalise outlier glyph widths."""
import sys
from fontTools.ttLib import TTFont

W = 1233  # cell width inherited from DejaVu Sans Mono (2048 upm)
for p in sys.argv[1:]:
    f = TTFont(p)
    glyf, hmtx = f["glyf"], f["hmtx"]
    for name, (adv, lsb) in list(hmtx.metrics.items()):
        if adv in (0, W):
            continue
        g = glyf[name]
        if g.numberOfContours > 0:
            g.recalcBounds(glyf)
            w = g.xMax - g.xMin
            s = min(1, (W * 0.9) / w) if w else 1
            if s < 1:
                g.coordinates.scale((s, s))
                g.recalcBounds(glyf)
            dx = round((W - (g.xMax - g.xMin)) / 2 - g.xMin)
            g.coordinates.translate((dx, 0))
            g.recalcBounds(glyf)
            hmtx[name] = (W, g.xMin)
        else:
            hmtx[name] = (W, 0)
    f["post"].isFixedPitch = 1
    f["OS/2"].panose.bProportion = 9
    f["OS/2"].xAvgCharWidth = W
    f.save(p)
    print("patched", p)
