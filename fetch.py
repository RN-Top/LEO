"""Download paintings from
Wikimedia Commons."""

import io

import requests
import streamlit as st
from PIL import Image

API = "https://commons.wikimedia.org/w/api.php"
UA = "LeonardoLenses/1.0 (Streamlit app)"
HEAD = {"User-Agent": UA}
WIDTH = 1400


def _ask(extra):
    q = {
        "action": "query",
        "format": "json",
        "prop": "imageinfo",
        "iiprop": "url",
        "iiurlwidth": WIDTH,
    }
    q.update(extra)
    r = requests.get(
        API, params=q,
        headers=HEAD, timeout=20,
    )
    r.raise_for_status()
    data = r.json().get("query", {})
    pages = data.get("pages", {})
    for page in pages.values():
        info = page.get("imageinfo")
        if info:
            i = info[0]
            return i.get("thumburl") or i["url"]
    return None


def find_url(file, search):
    url = _ask({"titles": "File:" + file})
    if url:
        return url
    return _ask({
        "generator": "search",
        "gsrsearch": search + " filetype:bitmap",
        "gsrnamespace": 6,
        "gsrlimit": 1,
    })


@st.cache_data(show_spinner=False)
def get_bytes(file, search):
    url = find_url(file, search)
    if not url:
        return None
    r = requests.get(
        url, headers=HEAD, timeout=40,
    )
    r.raise_for_status()
    return r.content


def fit(img):
    if img.width > WIDTH:
        h = int(img.height * WIDTH / img.width)
        img = img.resize((WIDTH, h))
    return img


def to_image(raw):
    img = Image.open(io.BytesIO(raw))
    return fit(img.convert("RGB"))
