#!/usr/bin/env python3
"""Publica por goteo la cola: como máximo un artículo por web cada 2 días, alternando las webs.

Cola: scripts/blog/programados/tanda-N/<site>.md (se consume en orden). Lo publicado pasa a
scripts/blog/lotes/tanda-N/. Si un día no se ejecuta, no se acumulan publicaciones.
Uso desde la raíz: python scripts/blog/publicar.py [AAAA-MM-DD]
"""
import datetime, json, re, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import generar

INICIO = datetime.date(2026, 12, 23)
CADA = 2  # días entre dos artículos de la misma web
COLA = Path("scripts/blog/programados")
HECHO = Path("scripts/blog/lotes")
ESTADO = COLA / "estado.json"


def bloques(fichero):
    return [b for b in re.split(r"(?m)^(?==== )", fichero.read_text(encoding="utf-8")) if b.startswith("=== ")]


def relacionados(site, bloque):
    """Los artículos citados que aún no han salido se sustituyen por otros ya publicados."""
    blog = Path("apps") / site / "blog"
    existentes = sorted(p.stem for p in blog.glob("*.html") if p.stem != "index")
    slug = bloque[4:].split("|")[0].strip()
    pedidos = [s.strip() for s in re.search(r"(?m)^r: (.*)$", bloque)[1].split(",")]
    elegidos = [s for s in pedidos if s in existentes]
    desde = sum(map(ord, slug)) % len(existentes)  # reparte los enlaces entre todo el blog
    for s in existentes[desde:] + existentes[:desde]:
        if len(elegidos) >= 3:
            break
        if s != slug and s not in elegidos:
            elegidos.append(s)
    return re.sub(r"(?m)^r: .*$", "r: " + ", ".join(elegidos), bloque)


def main(hoy):
    estado = json.loads(ESTADO.read_text()) if ESTADO.exists() else {}
    salen = []
    for i, site in enumerate(sorted(generar.CTA)):
        ultima = estado.get(site)
        if ultima:
            if (hoy - datetime.date.fromisoformat(ultima)).days < CADA:
                continue
        elif hoy < INICIO + datetime.timedelta(days=i % CADA):
            continue
        cola = sorted(COLA.glob(f"tanda-*/{site}.md"))
        if cola:
            salen.append((site, cola[0]))
    if not salen:
        return print("Hoy no toca publicar nada.")

    with tempfile.TemporaryDirectory() as tmp:
        for site, fichero in salen:
            (Path(tmp) / f"{site}.md").write_text(relacionados(site, bloques(fichero)[0]), encoding="utf-8")
        (Path(tmp) / "revisado.txt").write_text("diciembre 2026", encoding="utf-8")
        generar.main(tmp, hoy.isoformat())

    for site, fichero in salen:
        primero, *resto = bloques(fichero)
        destino = HECHO / fichero.parent.name / fichero.name
        destino.parent.mkdir(parents=True, exist_ok=True)
        with destino.open("a", encoding="utf-8", newline="\n") as f:
            f.write(primero.rstrip() + "\n\n")
        if resto:
            fichero.write_text("".join(resto), encoding="utf-8", newline="\n")
        else:
            fichero.unlink()
            if not any(fichero.parent.glob("*.md")):
                for sobra in fichero.parent.iterdir():
                    sobra.unlink()
                fichero.parent.rmdir()
        estado[site] = hoy.isoformat()
    ESTADO.write_text(json.dumps(estado, indent=1) + "\n", encoding="utf-8")
    print("Publicados:", len(salen))


def pendientes():
    return sum(len(bloques(f)) for f in COLA.glob("tanda-*/*.md"))


if __name__ == "__main__":
    main(datetime.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.date.today())
