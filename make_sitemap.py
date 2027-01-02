#!/usr/bin/env python3
"""Rebuild sitemap.xml from the store's categories and visible products.
Run: python3 make_sitemap.py   (then: firebase deploy --only hosting)"""
import json, urllib.request
from urllib.parse import quote
from xml.sax.saxutils import escape

SITE = "https://baddiescart.web.app"
DB = "https://horny-code-default-rtdb.firebaseio.com"

def get(name):
    with urllib.request.urlopen(f"{DB}/{name}.json", timeout=30) as r:
        return json.load(r) or {}

paths = ["/"] + [f"/info/{p}" for p in ("about", "contact", "delivery", "returns", "privacy", "terms")]
products = {k: v for k, v in get("products").items() if v.get("visible")}
used = {v.get("cat") for v in products.values()}
paths += [f"/c/{quote(k)}" for k, v in get("categories").items() if v.get("visible", True) and k in used]
paths += [f"/p/{quote(k)}" for k in products]

urls = "\n".join(f"<url><loc>{escape(SITE + p)}</loc></url>" for p in paths)
with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n")
print(f"{len(paths)} URLs written to sitemap.xml")
