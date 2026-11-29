"""Fold a painting like paper."""

import numpy as np
from PIL import Image

MODES = [
    "Blend both sides",
    "Left/top side + its mirror",
    "Right/bottom side + its mirror",
    "Difference (dark = match)",
]


def _halves(a, x):
    """Two sides of the fold, both
    running outward from the line."""
    w = a.shape[1]
    n = min(x, w - x)
    n = max(n, 1)
    first = a[:, x - n:x][:, ::-1]
    second = a[:, x:x + n]
    return first, second


def _fold_cols(a, x, mode, alpha):
    f, s = _halves(a, x)
    f = f.astype(float)
    s = s.astype(float)
    if mode == MODES[0]:
        side = alpha * f + (1 - alpha) * s
    elif mode == MODES[1]:
        side = f
    elif mode == MODES[2]:
        side = s
    else:
        side = np.abs(f - s)
    side = side.clip(0, 255)
    side = side.astype(np.uint8)
    return np.concatenate(
        [side[:, ::-1], side], axis=1,
    )


def fold(img, axis, pos, mode, alpha):
    """axis: 'Vertical' or 'Horizontal'.
    pos: 0-1 where the fold line sits."""
    a = np.asarray(img)
    if axis == "Horizontal":
        a = a.transpose(1, 0, 2)
    x = int(a.shape[1] * pos)
    x = min(max(x, 1), a.shape[1] - 1)
    out = _fold_cols(a, x, mode, alpha)
    if axis == "Horizontal":
        out = out.transpose(1, 0, 2)
    out = np.ascontiguousarray(out)
    return Image.fromarray(out)
