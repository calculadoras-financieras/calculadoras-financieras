#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Valida los blogs: tarjetas, sitemap, enlaces internos, JSON-LD, medición y página 404.

Las direcciones públicas van sin .html: Cloudflare Pages redirige las que lo llevan.

Uso (desde la raíz del repo): python scripts/blog/validar.py
"""
import json
import re
import sys
from pathlib import Path
from xml.dom import minidom

errores = []
MEDICION = '<script src="/assets/medicion.js" defer></script>'
medicion = set()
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
    tarjetas = re.findall(r'href="([^"/]+)" class="article-link"', index)
    if len(tarjetas) != len(set(tarjetas)):
        errores.append(f"{site}: tarjetas duplicadas")
    articulos = [p for p in blog.glob("*.html") if p.name != "index.html"]
    for p in articulos:
        t = p.read_text(encoding="utf-8")
        if p.stem not in tarjetas:
            errores.append(f"{p}: sin tarjeta en el índice")
        if f"/blog/{p.stem}</loc>" not in sitemap:
            errores.append(f"{p}: falta en sitemap.xml")
        for enlace in re.findall(r'href="([a-z0-9-]+)"', t):
            if not (blog / f"{enlace}.html").exists():
                errores.append(f"{p}: enlace roto a {enlace}")
        if re.search(r'\.html["<#?]', t):
            errores.append(f"{p}: dirección con .html")
        if MEDICION not in t:
            errores.append(f"{p}: falta medicion.js")
        if re.search(r"<(?:p|li|td)>[^<\n]*\*\*[^*\n<]+\*\*", t):
            errores.append(f"{p}: markdown sin convertir")
    if ".html" in sitemap or '.html"' in index:
        errores.append(f"{site}: dirección con .html en el sitemap o en el índice")
    if not (blog.parent / "404.html").exists():
        errores.append(f"{site}: falta 404.html")
    js = blog.parent / "assets/medicion.js"
    medicion.add(js.read_text(encoding="utf-8") if js.exists() else None)
    print(f"{site}: {len(articulos)} artículos, {len(tarjetas)} tarjetas, {sitemap.count('<loc>')} URLs")

if len(medicion) != 1 or None in medicion:
    errores.append("assets/medicion.js falta en alguna web o no es idéntico en todas")
print(f"Problemas: {len(errores)}")
print("\n".join(errores[:50]))
sys.exit(1 if errores else 0)
