"""Leonardo Lenses - fold, mirror,
flip and grid Leonardo's paintings."""

import streamlit as st
from PIL import Image

import fetch
import tabs_a
import tabs_b
from paintings import NAMES, P

st.set_page_config(
    page_title="Leonardo Lenses",
    layout="wide",
)


def load(name):
    info = P[name]
    try:
        raw = fetch.get_bytes(
            info["file"], info["search"])
    except Exception as e:
        st.error(f"Could not load: {e}")
        return None
    if raw is None:
        st.error("Image not found on Commons.")
        return None
    return fetch.to_image(raw)


def pick(label, key):
    src = st.radio(
        label + " from",
        ["Library", "My own upload"],
        horizontal=True, key=key + "_src",
    )
    if src == "My own upload":
        up = st.file_uploader(
            "Upload an image",
            type=["jpg", "jpeg", "png"],
            key=key + "_up",
        )
        if up is None:
            return None
        img = Image.open(up).convert("RGB")
        return fetch.fit(img)
    name = st.selectbox(
        "Painting", NAMES, key=key + "_pick")
    st.caption(P[name]["year"])
    with st.spinner("Loading painting..."):
        return load(name)


st.title("Leonardo Lenses")
st.caption(
    "Fold, mirror, flip, grid and"
    " replicate Leonardo's paintings.")

with st.sidebar:
    st.header("Painting")
    img = pick("Painting", "main")

if img is None:
    st.info("Choose a painting to start.")
    st.stop()

names = ["Fold", "Mirror & Flip", "Grid",
         "Replicate", "Overlay", "Effects"]
t = st.tabs(names)

with t[0]:
    tabs_a.fold_tab(img)
with t[1]:
    tabs_a.flip_tab(img)
with t[2]:
    tabs_b.grid_tab(img)
with t[3]:
    tabs_b.tile_tab(img)
with t[4]:
    tabs_b.overlay_tab(
        img, lambda: pick("Second", "two"))
with t[5]:
    tabs_b.effect_tab(img)

st.caption(
    "Images: Wikimedia Commons"
    " (public domain).")
