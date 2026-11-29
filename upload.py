"""Open many kinds of uploaded
files as one image."""

import io

import streamlit as st
from PIL import Image, ImageOps

import fetch

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

TYPES = [
    "jpg", "jpeg", "png", "webp",
    "gif", "bmp", "tif", "tiff",
    "heic", "heif", "avif", "pdf",
]


def _pdf(raw, key):
    try:
        import fitz
    except ImportError:
        st.error("PDF support is not installed.")
        return None
    doc = fitz.open(stream=raw, filetype="pdf")
    n = doc.page_count
    page = 1
    if n > 1:
        page = st.number_input(
            f"Page (1-{n})", 1, n, 1,
            key=key + "_page",
        )
    pix = doc[page - 1].get_pixmap(dpi=150)
    img = Image.frombytes(
        "RGB", (pix.width, pix.height),
        pix.samples,
    )
    doc.close()
    return img


def _picture(raw, key):
    img = Image.open(io.BytesIO(raw))
    frames = getattr(img, "n_frames", 1)
    if frames > 1:
        f = st.number_input(
            f"Frame (1-{frames})",
            1, frames, 1,
            key=key + "_frame",
        )
        img.seek(f - 1)
    img = ImageOps.exif_transpose(img)
    return img.convert("RGB")


def read(up, key):
    """Turn an uploaded file into
    an RGB image, or None."""
    raw = up.getvalue()
    name = up.name.lower()
    try:
        if name.endswith(".pdf"):
            img = _pdf(raw, key)
        else:
            img = _picture(raw, key)
    except Exception as e:
        st.error(f"Could not open this file: {e}")
        return None
    if img is None:
        return None
    return fetch.fit(img)
