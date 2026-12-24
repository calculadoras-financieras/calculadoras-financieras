# -*- coding: utf-8 -*-
"""Plantilla HTML de los artículos del blog (8 microsites)."""
import json
import re

SITES = {
    "simular-hipoteca": {
        "domain": "simular-hipoteca.es",
        "calc_name": "Simulador de Hipoteca",
        "calc_short": "Hipoteca",
        "icon": "🏠",
        "active_idx": 0,
    },
    "calculadora-irpf": {
        "domain": "calculadora-irpf.es",
        "calc_name": "Calculadora de IRPF",
        "calc_short": "IRPF",
        "icon": "📋",
        "active_idx": 1,
    },
    "calculadora-finiquito": {
        "domain": "calculadora-finiquito.es",
        "calc_name": "Calculadora de Finiquito",
        "calc_short": "Finiquito",
        "icon": "📄",
        "active_idx": 2,
    },
    "calculadora-pension": {
        "domain": "calculadora-pension.es",
        "calc_name": "Calculadora de Pensión",
        "calc_short": "Pensión",
        "icon": "👴",
        "active_idx": 3,
    },
    "calculadora-inversion": {
        "domain": "calculadora-inversion.es",
        "calc_name": "Calculadora de Inversión",
        "calc_short": "Inversión",
        "icon": "📈",
        "active_idx": 4,
    },
    "calculadora-ahorro": {
        "domain": "calculadora-ahorro.es",
        "calc_name": "Calculadora de Ahorro",
        "calc_short": "Ahorro",
        "icon": "🏦",
        "active_idx": 5,
    },
    "calculadora-prestamo": {
        "domain": "calculadora-prestamo.es",
        "calc_name": "Calculadora de Préstamo",
        "calc_short": "Préstamo",
        "icon": "💳",
        "active_idx": 6,
    },
    "calculadora-salario": {
        "domain": "calculadora-salario.com",
        "calc_name": "Calculadora de Salario Neto",
        "calc_short": "Salario",
        "icon": "💰",
        "active_idx": 7,
    },
}

NAV_ITEMS = [
    ("https://simular-hipoteca.es", "🏠 Hipoteca"),
    ("https://calculadora-irpf.es", "📋 IRPF"),
    ("https://calculadora-finiquito.es", "📄 Finiquito"),
    ("https://calculadora-pension.es", "👴 Pensión"),
    ("https://calculadora-inversion.es", "📈 Inversión"),
    ("https://calculadora-ahorro.es", "🏦 Ahorro"),
    ("https://calculadora-prestamo.es", "💳 Préstamo"),
    ("https://calculadora-salario.com", "💰 Salario"),
]

FAVICON = 'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAzMiAzMiI+PHJlY3Qgd2lkdGg9IjMyIiBoZWlnaHQ9IjMyIiByeD0iNiIgZmlsbD0iIzBGMkE0QSIvPjx0ZXh0IHg9IjE2IiB5PSIyMyIgZm9udC1mYW1pbHk9Ikdlb3JnaWEsc2VyaWYiIGZvbnQtc2l6ZT0iMjAiIGZvbnQtd2VpZ2h0PSJib2xkIiBmaWxsPSIjMDBCODk0IiB0ZXh0LWFuY2hvcj0ibWlkZGxlIj5DPC90ZXh0Pjwvc3ZnPg=='


def article_html(site_key, article, today, updated):
    """Genera HTML completo de un artículo."""
    s = SITES[site_key]
    domain = s["domain"]
    url = f"https://{domain}/blog/{article['slug']}"
    bc_label = article.get("breadcrumb", article["title"][:40])

    # Nav cross-site
    nav_html_lines = []
    for i, (href, label) in enumerate(NAV_ITEMS):
        cls = "cl active" if i == s["active_idx"] else "cl"
        aria = ' aria-current="page"' if i == s["active_idx"] else ""
        if i == s["active_idx"]:
            nav_html_lines.append(f'  <a href="/" class="{cls}"{aria}>{label}</a>')
        else:
            nav_html_lines.append(f'  <a href="{href}" class="{cls}">{label}</a>')
    nav_html = "\n".join(nav_html_lines)

    # Body content (sections rendered)
    body_sections = []
    for sec in article["sections"]:
        body_sections.append(f"<h2>{sec['h2']}</h2>")
        for block in sec["blocks"]:
            if block["type"] == "p":
                body_sections.append(f"<p>{block['html']}</p>")
            elif block["type"] == "dato":
                body_sections.append(f'<div class="dato"><strong>{block["label"]}:</strong> {block["html"]}</div>')
            elif block["type"] == "table":
                rows = []
                rows.append("<tr>" + "".join(f"<th>{h}</th>" for h in block["headers"]) + "</tr>")
                for r in block["rows"]:
                    rows.append("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>")
                body_sections.append("<table>" + "".join(rows) + "</table>")
            elif block["type"] == "ul":
                items = "".join(f"<li>{it}</li>" for it in block["items"])
                body_sections.append(f"<ul>{items}</ul>")
    body_html = "\n".join(body_sections)

    # Índice (solo artículos con varios apartados y formato nuevo)
    faq = article.get("faq") or []
    fuentes = article.get("fuentes") or []
    if fuentes and len(article["sections"]) >= 3:
        for n, sec in enumerate(article["sections"], 1):
            body_html = body_html.replace(f"<h2>{sec['h2']}</h2>", f'<h2 id="s{n}">{sec["h2"]}</h2>', 1)
        indice = "".join(f'<li><a href="#s{n}">{sec["h2"]}</a></li>' for n, sec in enumerate(article["sections"], 1))
        body_html = f'<div class="dato"><strong>En este artículo</strong><ul>{indice}</ul><a href="/">→ {article["cta_btn"]}</a></div>\n' + body_html

    schema_faq = ""
    if faq:
        body_html += "\n<h2>Preguntas frecuentes</h2>\n" + "\n".join(f"<h3>{q}</h3>\n<p>{a}</p>" for q, a in faq)
        datos = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faq]}
        schema_faq = f'<script type="application/ld+json">{json.dumps(datos, ensure_ascii=False)}</script>\n'
    if fuentes:
        enlaces = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' for n, u in fuentes)
        body_html += f"\n<h2>Fuentes oficiales</h2>\n<ul>{enlaces}</ul>"

    # Related articles
    related_items = "".join(
        f'<li><a href="{r["slug"]}">{r["label"]}</a></li>'
        for r in article["related"]
    )

    schema_article = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": article["h1"],
        "url": url,
        "datePublished": today,
        "dateModified": today,
        "author": {"@type": "Organization", "name": "Calculadoras Financieras España", "url": "https://calculadoras-financieras.es"},
    }
    schema_breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": s["calc_short"], "item": f"https://{domain}"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"https://{domain}/blog/"},
            {"@type": "ListItem", "position": 3, "name": bc_label, "item": url},
        ],
    }

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{article['title']} | {s['calc_name']}</title>
<meta name="description" content="{article['meta_desc']}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{article['title']}">
<meta property="og:description" content="{article['meta_desc']}">
<meta property="og:type" content="article">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://{domain}/og-image.jpg">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:system-ui,-apple-system,Arial,sans-serif;max-width:820px;margin:0 auto;padding:24px 20px;color:#1a2e44;line-height:1.75;font-size:16px}}
h1{{color:#065f46;font-size:1.9rem;margin-bottom:.4rem;line-height:1.2}}
h2{{color:#065f46;font-size:1.25rem;margin:2rem 0 .6rem;border-bottom:2px solid #10B981;padding-bottom:.3rem}}
p{{margin-bottom:1rem}}
.cta-box{{background:#ecfdf5;border:2px solid #10B981;border-radius:10px;padding:22px;margin:2.5rem 0;text-align:center}}
.cta-box strong{{display:block;font-size:1.1rem;color:#065f46;margin-bottom:.4rem}}
.cta-box span{{color:#374151;font-size:.95rem}}
.cta-box a{{display:inline-block;margin-top:14px;background:#065f46;color:#fff;padding:12px 28px;border-radius:7px;text-decoration:none;font-weight:700;font-size:.95rem}}
.dato{{background:#fff7e6;border-left:4px solid #c9a84c;padding:12px 16px;margin:1rem 0;border-radius:0 6px 6px 0}}
table{{width:100%;border-collapse:collapse;margin:1rem 0;font-size:.9rem}}
th{{background:#065f46;color:#fff;padding:9px 12px;text-align:left}}
td{{padding:8px 12px;border-bottom:1px solid #e2e8f0}}
tr:nth-child(even) td{{background:#f8fafc}}
ul{{margin:1rem 0 1rem 1.5rem}}
li{{margin-bottom:.4rem}}
nav.breadcrumb{{font-size:.85rem;color:#6b7280;margin-bottom:1.5rem}}
nav.breadcrumb a{{color:#10B981;text-decoration:none}}
footer{{margin-top:3rem;padding-top:1rem;border-top:1px solid #e2e8f0;font-size:.85rem;color:#6b7280}}
footer a{{color:#10B981;text-decoration:none}}
@media(max-width:600px){{h1{{font-size:1.5rem}}body{{padding:16px 14px}}}}
</style>
<script type="application/ld+json">{json.dumps(schema_article, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(schema_breadcrumb, ensure_ascii=False)}</script>
<link rel="icon" type="image/svg+xml" href="{FAVICON}">
{schema_faq}<script src="/assets/medicion.js" defer></script>
</head>
<style>
html{{background:#1b2838}}
body{{background:#1b2838!important;color:#c8d8e8!important}}
h1{{color:#e2e8f0!important}}
h2{{color:#e2e8f0!important;border-bottom-color:#3d5470!important}}
h3{{color:#e2e8f0!important}}
strong{{color:#e2e8f0!important}}
p{{color:#a8c4d8!important}}
a{{color:#00e5a8!important}}
table{{background:#253545}}
th{{background:#2e4055!important;color:#e2e8f0!important;border-color:#3d5470!important}}
td{{color:#a8c4d8!important;border-color:#3d5470!important}}
tr:nth-child(even) td{{background:#253545!important}}
tr:hover td{{background:rgba(255,255,255,.04)!important}}
.dato,.cta-box{{background:#253545!important;border-color:#3d5470!important;color:#a8c4d8!important}}
footer{{color:#5c7a96!important;border-top-color:#3d5470!important}}
footer a{{color:#00e5a8!important}}
nav.breadcrumb{{color:#5c7a96!important}}
nav.breadcrumb a{{color:#00e5a8!important}}
li{{color:#a8c4d8}}
.cl-bar{{width:100vw!important;margin-left:calc(-50vw + 50%)!important;box-sizing:border-box!important;max-width:100vw!important}}
@media(max-width:640px){{
  body{{padding:0 0 40px!important;font-size:15px}}
  h1{{font-size:1.4rem!important}}
  h2{{font-size:1.15rem!important}}
  .cl-bar{{padding:6px 8px!important;gap:4px!important}}
  .cl{{padding:5px 9px!important;font-size:11px!important}}
  table{{font-size:.82rem}}
  th,td{{padding:6px 8px!important}}
  .cta-box{{padding:16px!important}}
  .cta-box a{{width:100%;display:block;text-align:center;box-sizing:border-box}}
}}
</style>
<body>
<style>
.cl-bar{{background:var(--surface,#253545);border-bottom:1px solid var(--border,#3d5470);padding:10px 16px;display:flex;flex-wrap:wrap;gap:6px;overflow-x:auto;justify-content:center;position:sticky;top:0;z-index:100}}
.cl-bar::-webkit-scrollbar{{display:none}}
.cl{{display:inline-flex;align-items:center;padding:7px 14px;font-size:12px;color:var(--text-dim,#a8c4d8);text-decoration:none;border:1.5px solid var(--border,#3d5470);border-radius:8px;transition:all .2s;white-space:nowrap;font-family:'DM Sans',system-ui,sans-serif;font-weight:600;background:var(--surface2,#2e4055)}}
.cl:hover{{color:var(--text,#e2e8f0);border-color:var(--gold,#00e5a8);background:rgba(0,229,168,.08)}}
.cl.active{{color:var(--gold,#00e5a8);border-color:var(--gold,#00e5a8);background:rgba(0,229,168,.1)}}
</style>
<nav class="cl-bar" aria-label="Otras calculadoras">
{nav_html}
</nav>
<nav class="breadcrumb"><a href="/">← {s['calc_name']}</a> / <a href="./">Blog</a> / {bc_label}</nav>

<h1>{article['h1']}</h1>
<p><em>Actualizado: {updated}</em></p>
<p>{article['intro']}</p>

{body_html}

<div class="cta-box">
  <strong>{article['cta_title']}</strong>
  <span>{article['cta_desc']}</span>
  <a href="/">{article['cta_btn']} →</a>
</div>

<footer>
  <p>{article['footer_note']}</p>
  <p style="margin-top:.5rem">Ver también: {' · '.join(f'<a href="{r["slug"]}">{r["label"]}</a>' for r in article['related'])} · <a href="/">{s['calc_name']}</a></p>
</footer>
<aside style="background:#253545;border:1px solid #3d5470;border-radius:12px;padding:22px;margin:2.5rem 0">
  <p style="font-size:.8rem;font-weight:600;color:#00e5a8;letter-spacing:.08em;text-transform:uppercase;margin-bottom:12px">Más artículos</p>
  <ul style="list-style:none;display:flex;flex-direction:column;gap:10px">
    {related_items}
  </ul>
  <a href="./" style="display:inline-block;margin-top:16px;font-size:.85rem;color:#94a3b8;text-decoration:none">← Ver todos los artículos del blog</a>
</aside>
</body>
</html>
"""
    return html


# ============================================================================
# CONTENIDO DE LOS 40 ARTÍCULOS
# (5 por site, alta intención de búsqueda, sin duplicados)
