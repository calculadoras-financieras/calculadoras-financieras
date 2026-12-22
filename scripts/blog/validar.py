#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Valida los blogs: tarjetas, sitemap, enlaces internos y JSON-LD.

Uso (desde la raíz del repo): python scripts/blog/validar.py
"""
import json
import re
import sys
from pathlib import Path
from xml.dom import minidom

errores = []
for blog in sorted(Path("apps").glob("*/blog")):
    site = blog.parent.name
    index = (blog / "index.html").read_text(encoding="utf-8")
    sitemap = (blog.parent / "sitemap.xml").read_text(encoding="utf-8")
    minidom.parseString(sitemap.encode("utf-8"))
    for bloque in re.findall(r'<script type="application/ld\+json">(.*?)</script>', index, re.S):
        try:
            datos = json.loads(bloque)
            if "itemListElement" in datos and "numberOfItems" in datos:
                n = len(datos["itemListElement"])
                if n != datos["numberOfItems"] or n != len(re.findall(r'class="article-link"', index)):
                    errores.append(f"{site}: el ItemList no coincide con las tarjetas")
        except ValueError as e:
            errores.append(f"{site}: JSON-LD del índice no válido ({e})")
    tarjetas = re.findall(r'href="([^"/]+\.html)" class="article-link"', index)
    if len(tarjetas) != len(set(tarjetas)):
        errores.append(f"{site}: tarjetas duplicadas")
    articulos = [p for p in blog.glob("*.html") if p.name != "index.html"]
    for p in articulos:
        t = p.read_text(encoding="utf-8")
        if p.name not in tarjetas:
            errores.append(f"{p}: sin tarjeta en el índice")
        if f"/blog/{p.name}" not in sitemap:
            errores.append(f"{p}: falta en sitemap.xml")
        for enlace in re.findall(r'href="([a-z0-9-]+\.html)"', t):
            if not (blog / enlace).exists():
                errores.append(f"{p}: enlace roto a {enlace}")
        if re.search(r"<(?:p|li|td)>[^<\n]*\*\*[^*\n<]+\*\*", t):
            errores.append(f"{p}: markdown sin convertir")
    print(f"{site}: {len(articulos)} artículos, {len(tarjetas)} tarjetas, {sitemap.count('<loc>')} URLs")

print(f"Problemas: {len(errores)}")
print("\n".join(errores[:50]))
sys.exit(1 if errores else 0)
