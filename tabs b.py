"""Grid, Replicate, Overlay and
Effects tabs."""

import streamlit as st

import grid
import lenses
from saving import save_button


def grid_tab(img):
    st.subheader("Grid and guide lines")
    a, b = st.columns(2)
    rows = a.slider("Rows", 1, 24, 3)
    cols = b.slider("Columns", 1, 24, 3)
    opts = {
        "rows": rows,
        "cols": cols,
        "center": st.checkbox("Center cross", True),
        "golden": st.checkbox("Golden ratio lines"),
        "diag": st.checkbox("Diagonals"),
        "circle": st.checkbox("Center circle"),
        "color": st.selectbox(
            "Line color", list(grid.COLORS)),
        "width": st.slider("Line width", 1, 8, 2),
    }
    out = grid.draw(img, opts)
    st.image(out)
    save_button(out, "grid")


def tile_tab(img):
    st.subheader("Replicate it")
    kind = st.radio(
        "Pattern",
        ["Kaleidoscope", "Side mirror", "Repeat"],
        horizontal=True,
    )
    size = st.slider("Size of each copy",
                     200, 900, 600, 50)
    out = lenses.tile(img, kind, size)
    st.image(out)
    save_button(out, "replicated")


def overlay_tab(img, pick_other):
    st.subheader("Lay two paintings together")
    other = pick_other()
    if other is None:
        st.info("Pick a second painting.")
        return
    flip = st.selectbox(
        "Flip the second one?", lenses.FLIPS)
    other = lenses.flip(other, flip)
    mode = st.radio(
        "Mix",
        ["Blend", "Difference",
         "Multiply", "Screen"],
        horizontal=True,
    )
    alpha = 0.5
    if mode == "Blend":
        alpha = st.slider(
            "Second painting strength",
            0.0, 1.0, 0.5, 0.05)
    out = lenses.overlay(img, other, alpha, mode)
    st.image(out)
    save_button(out, "overlay")


def effect_tab(img):
    st.subheader("Effects")
    mode = st.selectbox("Lens", lenses.EFFECTS)
    out = lenses.effect(img, mode)
    st.image(out)
    save_button(out, "effect")
