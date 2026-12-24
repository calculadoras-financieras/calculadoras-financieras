#!/usr/bin/env python3
"""Revisa la cola de artículos programados y simula su publicación en una copia temporal.

Uso desde la raíz: python scripts/blog/revisar_cola.py [site]
"""
import datetime, os, re, shutil, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

RAIZ = Path.cwd()
sys.path.insert(0, str(RAIZ / "scripts/blog"))
import generar
import publicar

solo = sys.argv[1] if len(sys.argv) > 1 else None
tandas = sorted(d for d in (RAIZ / "scripts/blog/programados").iterdir() if d.is_dir())
sites = [solo] if solo else sorted(generar.CTA)
errores = []
for site in sites:
    disponibles = {p.stem for p in (RAIZ / "apps" / site / "blog").glob("*.html")} - {"index"}
    titulos = Counter()
    total = 0
    for tanda in tandas:
        src = tanda / f"{site}.md"
        if not src.exists():  # ya publicado entero
            continue
        try:
            arts = generar.parse(src.read_text(encoding="utf-8"))
        except Exception as e:
            errores.append(f"{tanda.name}/{site}: formato no válido ({e!r})")
            continue
        nuevos = [a["slug"] for a in arts]
        for s in {x for x in nuevos if nuevos.count(x) > 1 or x in disponibles}:
            errores.append(f"{tanda.name}/{site}: slug repetido {s}")
        visibles = disponibles | set(nuevos)
        for a in arts:
            total += 1
            donde = f"{tanda.name}/{site}/{a['slug']}"
            titulos[a["title"].lower()] += 1
            texto = a["intro"] + " " + str(a["sections"]) + str(a["faq"])
            palabras = len(re.findall(r"[a-záéíóúñü]{2,}", re.sub(r"<[^>]+>|'(type|blocks|h2|html|label|items|headers|rows)'", " ", texto), re.I))
            if not re.fullmatch(r"[a-z0-9-]+", a["slug"]):
                errores.append(f"{donde}: slug con caracteres no válidos")
            if len(a.get("meta_desc", "")) not in range(70, 161):
                errores.append(f"{donde}: meta description de {len(a.get('meta_desc', ''))} caracteres (70-160)")
            if '"' in a["title"] + a.get("meta_desc", ""):
                errores.append(f"{donde}: comillas dobles en título o descripción")
            if "breadcrumb" not in a:
                errores.append(f"{donde}: falta b:")
            rel = a.get("related", [])
            if len(rel) != 3 or any(r not in visibles or r == a["slug"] for r in rel):
                errores.append(f"{donde}: r: necesita 3 slugs publicados antes o en la misma tanda {rel}")
            if len(a["sections"]) < 3 or len(a["faq"]) < 2 or any(not r for _, r in a["faq"]) or not a["fuentes"]:
                errores.append(f"{donde}: mínimo 3 apartados, 2 preguntas con respuesta y 1 fuente")
            if palabras < 450:
                errores.append(f"{donde}: solo {palabras} palabras (mínimo 450)")
        disponibles |= set(nuevos)
    errores += [f"{site}: título repetido «{t}»" for t, n in titulos.items() if n > 1]
    print(f"{site}: {total} artículos en cola")

if not errores and not solo:  # simula el goteo completo en una copia
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(RAIZ / "scripts/blog", Path(tmp) / "scripts/blog")
        for site in sites:
            shutil.copytree(RAIZ / "apps" / site / "blog", Path(tmp) / "apps" / site / "blog")
            (Path(tmp) / "apps" / site / "assets").mkdir()
            for fichero in ("sitemap.xml", "404.html", "assets/medicion.js"):
                shutil.copy(RAIZ / "apps" / site / fichero, Path(tmp) / "apps" / site / fichero)
        os.chdir(tmp)
        dia = datetime.date.today()
        salida = sys.stdout
        with open(os.devnull, "w") as nada:
            sys.stdout = nada
            for _ in range(600):
                if not publicar.pendientes():
                    break
                publicar.main(dia)
                dia += datetime.timedelta(days=1)
            sys.stdout = salida
        print("La cola se agota el", dia - datetime.timedelta(days=1), "· pendientes:", publicar.pendientes())
        sobran = publicar.pendientes()
        r = subprocess.run([sys.executable, str(RAIZ / "scripts/blog/validar.py")], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"})
        print(r.stdout)
        os.chdir(RAIZ)
        if r.returncode or sobran:
            errores.append("la simulación de publicación falla")

print(f"Problemas: {len(errores)}")
print("\n".join(errores[:80]))
sys.exit(1 if errores else 0)
