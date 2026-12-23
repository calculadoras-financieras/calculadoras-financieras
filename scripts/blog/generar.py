#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publica un lote de artículos: HTML + sitemap.xml + blog/index.html.

Uso (desde la raíz del repo):
    python scripts/blog/generar.py scripts/blog/lotes/AAAA-MM AAAA-MM-DD

Un fichero <site>.md por microsite. Formato de cada artículo:
    === slug | Título
    d: meta description (máx. 160 caracteres)
    b: etiqueta del breadcrumb
    r: slug-relacionado-1, slug-relacionado-2, slug-relacionado-3
    Párrafo de introducción.
    ## Subtítulo
    Párrafo con **negrita**.
    - elemento de lista
    | cabecera | cabecera |
    | celda | celda |
    > Etiqueta: texto destacado
    ? Pregunta frecuente
    = Respuesta de la pregunta anterior (un párrafo)
    f: clave-fuente-1, clave-fuente-2   (claves de fuentes.py)
Es idempotente: no sobrescribe artículos ni duplica entradas.
"""
import html, json, re, sys
from pathlib import Path

from plantilla import SITES, article_html
from fuentes import FUENTES

MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
CTA = {
    "simular-hipoteca": ("Calcula tu cuota", "Introduce importe, plazo e interés y compara escenarios.", "Simular mi hipoteca"),
    "calculadora-irpf": ("Calcula tu IRPF", "Estima tu cuota y tu tipo efectivo en menos de un minuto.", "Calcular mi IRPF"),
    "calculadora-finiquito": ("Calcula tu finiquito", "Introduce salario y fechas para estimar lo que te corresponde.", "Calcular mi finiquito"),
    "calculadora-pension": ("Estima tu pensión", "Introduce tu edad, años cotizados y base para hacer una estimación.", "Calcular mi pensión"),
    "calculadora-inversion": ("Simula tu inversión", "Comprueba cómo crece tu dinero con aportaciones periódicas.", "Simular mi inversión"),
    "calculadora-ahorro": ("Calcula tu plan de ahorro", "Averigua cuánto apartar cada mes para llegar a tu objetivo.", "Calcular mi ahorro"),
    "calculadora-prestamo": ("Calcula tu préstamo", "Consulta la cuota y el total de intereses antes de firmar.", "Calcular mi préstamo"),
    "calculadora-salario": ("Calcula tu sueldo neto", "Pasa de bruto a neto con retención y cotizaciones.", "Calcular mi salario neto"),
}
AVISO = "Información orientativa actualizada a {}. No constituye asesoramiento profesional; comprueba las cifras en el BOE o en el organismo oficial antes de decidir."


def inline(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t.strip())


def parse(text):
    arts = []
    for chunk in re.split(r"^=== ", text, flags=re.M)[1:]:
        lines = chunk.strip().split("\n")
        slug, title = (x.strip() for x in lines[0].split("|", 1))
        art = {"slug": slug, "title": title, "h1": title, "sections": [], "intro": "", "faq": [], "fuentes": []}
        blocks = None
        for line in lines[1:]:
            line = line.strip()
            if not line:
                continue
            if line[:3] == "d: ":
                art["meta_desc"] = line[3:]
            elif line[:3] == "b: ":
                art["breadcrumb"] = line[3:]
            elif line[:3] == "r: ":
                art["related"] = [s.strip() for s in line[3:].split(",")]
            elif line[:3] == "f: ":
                art["fuentes"] = [FUENTES[k.strip()] for k in line[3:].split(",")]
            elif line.startswith("? "):
                art["faq"].append([line[2:], ""])
            elif line.startswith("= "):
                art["faq"][-1][1] = inline(line[2:])
            elif line.startswith("## "):
                blocks = []
                art["sections"].append({"h2": line[3:], "blocks": blocks})
            elif blocks is None:
                art["intro"] += inline(line)
            elif line.startswith("- "):
                if not blocks or blocks[-1]["type"] != "ul":
                    blocks.append({"type": "ul", "items": []})
                blocks[-1]["items"].append(inline(line[2:]))
            elif line.startswith("|"):
                cells = [inline(c) for c in line.strip("|").split("|")]
                if not blocks or blocks[-1]["type"] != "table":
                    blocks.append({"type": "table", "headers": cells, "rows": []})
                else:
                    blocks[-1]["rows"].append(cells)
            elif line.startswith("> "):
                label, body = line[2:].split(":", 1)
                blocks.append({"type": "dato", "label": label, "html": inline(body)})
            else:
                blocks.append({"type": "p", "html": inline(line)})
        arts.append(art)
    return arts


def main(lote, fecha):
    y, m, _ = fecha.split("-")
    mes = f"{MESES[int(m) - 1]} {y}"
    total = 0
    nota = Path(lote) / "revisado.txt"
    revisado = nota.read_text(encoding="utf-8").strip() if nota.exists() else mes
    for src in sorted(Path(lote).glob("*.md")):
        site = src.stem
        domain = SITES[site]["domain"]
        blog = Path("apps") / site / "blog"
        arts = parse(src.read_text(encoding="utf-8"))
        nuevos = {a["slug"]: a["title"] for a in arts}
        for a in arts:
            rel = []
            for s in a["related"]:
                if s in nuevos:
                    rel.append({"slug": s, "label": nuevos[s]})
                else:
                    page = (blog / f"{s}.html").read_text(encoding="utf-8")  # falla si no existe
                    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S).group(1)
                    rel.append({"slug": s, "label": re.sub(r"<[^>]+>", "", h1).strip()})
            a["related"] = rel
            a["cta_title"], a["cta_desc"], a["cta_btn"] = CTA[site]
            a["footer_note"] = AVISO.format(revisado)

        index_path = blog / "index.html"
        sitemap_path = blog.parent / "sitemap.xml"
        index = index_path.read_text(encoding="utf-8")
        sitemap = sitemap_path.read_text(encoding="utf-8")
        for a in arts:
            slug = a["slug"]
            url = f"https://{domain}/blog/{slug}.html"
            path = blog / f"{slug}.html"
            if not path.exists():
                path.write_text(article_html(site, a, fecha, mes), encoding="utf-8", newline="\n")
                total += 1
            if url not in sitemap:
                sitemap = sitemap.replace("</urlset>", f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{fecha}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n</urlset>")
            if f'href="{slug}.html"' in index:
                continue
            num = max(map(int, re.findall(r'<div class="article-num">(\d+)', index))) + 1
            card = f'''        <article class="article-card">
            <a href="{slug}.html" class="article-link">
                <div class="article-num">{num:02d}</div>
                <div class="article-content">
                    <h2 class="article-title">{html.escape(a["title"], quote=False)}</h2>
                    <p class="article-desc">{html.escape(a["meta_desc"], quote=False)}</p>
                    <span class="article-cta">Leer artículo →</span>
                </div>
            </a>
        </article>
'''
            grid = re.search(r'\n[ \t]*</div>\s*<div class="cta-main"', index)
            index = index[:grid.start()] + "\n" + card.rstrip() + index[grid.start():]
        cards = index.count('<article class="article-card">')
        index = re.sub(r'(<span class="header-count">)\d+', rf"\g<1>{cards}", index)
        lista = []
        for pos, (slug, titulo) in enumerate(re.findall(r'href="([^"/]+)\.html" class="article-link">.*?<h2 class="article-title">(.*?)</h2>', index, re.S), 1):
            lista.append({"@type": "ListItem", "position": pos, "name": html.unescape(titulo.strip()), "url": f"https://{domain}/blog/{slug}.html"})

        def actualiza(m):
            datos = json.loads(m[2])
            if datos.get("@type") != "ItemList":
                return m[0]
            datos["itemListElement"], datos["numberOfItems"] = lista, len(lista)
            return m[1] + json.dumps(datos, ensure_ascii=False, indent=2) + m[3]

        index = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', actualiza, index, flags=re.S)
        index_path.write_text(index, encoding="utf-8", newline="\n")
        sitemap_path.write_text(sitemap, encoding="utf-8", newline="\n")
        print(f"{site}: {len(arts)} en lote, {cards} tarjetas en el índice")
    print(f"HTML nuevos: {total}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
