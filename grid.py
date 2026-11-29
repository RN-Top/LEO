"""Draw grids and guide lines
on top of a painting."""

from PIL import Image, ImageDraw

COLORS = {
    "Gold": (255, 200, 0),
    "Red": (255, 40, 40),
    "Cyan": (0, 230, 255),
    "White": (255, 255, 255),
    "Black": (0, 0, 0),
}

PHI = 0.618


def _v(d, x, h, c, w):
    d.line([(x, 0), (x, h)], fill=c, width=w)


def _h(d, y, wd, c, w):
    d.line([(0, y), (wd, y)], fill=c, width=w)


def draw(img, opts):
    """opts is a dict of settings
    from the Grid tab."""
    out = img.convert("RGB").copy()
    d = ImageDraw.Draw(out)
    W, H = out.size
    c = COLORS[opts["color"]]
    lw = opts["width"]

    rows = opts["rows"]
    cols = opts["cols"]
    for i in range(1, cols):
        _v(d, W * i / cols, H, c, lw)
    for i in range(1, rows):
        _h(d, H * i / rows, W, c, lw)

    if opts["center"]:
        _v(d, W / 2, H, c, lw + 2)
        _h(d, H / 2, W, c, lw + 2)

    if opts["golden"]:
        for t in (PHI, 1 - PHI):
            _v(d, W * t, H, c, lw)
            _h(d, H * t, W, c, lw)

    if opts["diag"]:
        d.line([(0, 0), (W, H)], fill=c, width=lw)
        d.line([(W, 0), (0, H)], fill=c, width=lw)

    if opts["circle"]:
        r = min(W, H) / 2
        box = [W / 2 - r, H / 2 - r,
               W / 2 + r, H / 2 + r]
        d.ellipse(box, outline=c, width=lw)

    return out


def fold_line(img, axis, pos):
    """Show where the fold will be."""
    out = img.copy()
    d = ImageDraw.Draw(out)
    W, H = out.size
    c = COLORS["Red"]
    if axis == "Vertical":
        _v(d, W * pos, H, c, 4)
    else:
        _h(d, H * pos, W, c, 4)
    return out
