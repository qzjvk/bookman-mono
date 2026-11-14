"""Python 3 fix for monospacifier.py: set_width() used float bearings,
which FontForge rejects. Center the outline by translating it instead."""
import sys
p = sys.argv[1]
s = open(p).read()
old = """        delta = width - glyph.width
        glyph.left_side_bearing += delta / 2
        glyph.right_side_bearing += delta - glyph.left_side_bearing
        glyph.width = width
"""
new = """        delta = width - glyph.width
        glyph.transform((1, 0, 0, 1, delta / 2.0, 0))
        glyph.width = int(round(width))
"""
if new in s:
    print("already patched")
else:
    assert old in s, "expected set_width() code not found"
    open(p, "w").write(s.replace(old, new))
    print("patched", p)
