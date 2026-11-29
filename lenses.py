"""Flip, replicate, overlay
and effect lenses."""

from PIL import Image, ImageChops
from PIL import ImageFilter, ImageOps

FLIPS = [
    "None",
    "Mirror left-right",
    "Flip top-bottom",
    "Rotate 180",
    "Rotate 90",
]

EFFECTS = [
    "Edges",
    "Negative",
    "Black and white",
    "High contrast",
    "Posterize",
    "Red only",
    "Green only",
    "Blue only",
]


def flip(img, mode):
    if mode == FLIPS[1]:
        return ImageOps.mirror(img)
    if mode == FLIPS[2]:
        return ImageOps.flip(img)
    if mode == FLIPS[3]:
        return img.rotate(180)
    if mode == FLIPS[4]:
        return img.rotate(90, expand=True)
    return img


def shrink(img, width):
    if img.width <= width:
        return img
    h = int(img.height * width / img.width)
    return img.resize((width, h))


def tile(img, kind, size):
    """Replicate a painting 2x2."""
    s = shrink(img, size)
    m = ImageOps.mirror(s)
    f = ImageOps.flip(s)
    r = s.rotate(180)
    if kind == "Kaleidoscope":
        cells = [s, m, f, r]
    elif kind == "Side mirror":
        cells = [s, m, s, m]
    else:
        cells = [s, s, s, s]
    w, h = s.size
    out = Image.new("RGB", (w * 2, h * 2))
    spots = [(0, 0), (w, 0), (0, h), (w, h)]
    for c, p in zip(cells, spots):
        out.paste(c, p)
    return out


def overlay(a, b, alpha, mode):
    b = b.resize(a.size)
    if mode == "Difference":
        return ImageChops.difference(a, b)
    if mode == "Multiply":
        return ImageChops.multiply(a, b)
    if mode == "Screen":
        return ImageChops.screen(a, b)
    return Image.blend(a, b, alpha)


def effect(img, mode):
    if mode == "Edges":
        g = img.convert("L")
        g = g.filter(ImageFilter.FIND_EDGES)
        return ImageOps.autocontrast(g)
    if mode == "Negative":
        return ImageOps.invert(img)
    if mode == "Black and white":
        return img.convert("L")
    if mode == "High contrast":
        return ImageOps.equalize(img)
    if mode == "Posterize":
        return ImageOps.posterize(img, 2)
    names = {"Red only": 0,
             "Green only": 1,
             "Blue only": 2}
    band = img.split()[names[mode]]
    return ImageOps.autocontrast(band)
