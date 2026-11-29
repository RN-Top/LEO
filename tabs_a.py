"""Fold and Flip tabs."""

import streamlit as st

import fold
import grid
import lenses
from saving import save_button


def fold_tab(img):
    st.subheader("Fold it like paper")
    axis = st.radio(
        "Fold direction",
        ["Vertical", "Horizontal"],
        horizontal=True,
    )
    pos = st.slider(
        "Fold line (0.5 = exact middle)",
        0.05, 0.95, 0.5, 0.005,
    )
    mode = st.selectbox("What to show", fold.MODES)
    alpha = 0.5
    if mode == fold.MODES[0]:
        alpha = st.slider(
            "Which side is stronger",
            0.0, 1.0, 0.5, 0.05,
        )
    twice = st.checkbox("Fold again the other way")

    st.caption("Where the fold is:")
    st.image(grid.fold_line(img, axis, pos))

    out = fold.fold(img, axis, pos, mode, alpha)
    if twice:
        other = "Horizontal"
        if axis == "Horizontal":
            other = "Vertical"
        out = fold.fold(out, other, 0.5, mode, alpha)

    st.caption("Folded:")
    st.image(out)
    save_button(out, "folded")


def flip_tab(img):
    st.subheader("Mirror, flip, rotate")
    mode = st.selectbox("Lens", lenses.FLIPS[1:])
    out = lenses.flip(img, mode)
    side = st.checkbox("Show next to original")
    if side:
        a, b = st.columns(2)
        a.image(img, caption="Original")
        b.image(out, caption=mode)
    else:
        st.image(out)
    save_button(out, "flipped")
