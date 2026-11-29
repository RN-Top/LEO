"""Download button for results."""

import io

import streamlit as st

def save_button(img, name):
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    st.download_button(
        "Save this image",
        buf.getvalue(),
        file_name=name + ".png",
        mime="image/png",
        key=name + "_save",
    )
