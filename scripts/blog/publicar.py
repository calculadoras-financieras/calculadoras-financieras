#!/usr/bin/env python3
"""Publica la tanda programada que toque (una por ejecución y como mínimo 14 días entre tandas).

Cola: scripts/blog/programados/AAAA-MM-DD/<site>.md. Lo publicado pasa a scripts/blog/lotes/.
Uso desde la raíz: python scripts/blog/publicar.py [AAAA-MM-DD]
"""
import datetime, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import generar

COLA = Path("scripts/blog/programados")
ULTIMA = COLA / "ultima.txt"


def main(hoy):
    if ULTIMA.exists() and (hoy - datetime.date.fromisoformat(ULTIMA.read_text().strip())).days < 14:
        return print("Aún no han pasado 14 días desde la última tanda.")
    tandas = sorted(d for d in COLA.iterdir() if d.is_dir() and d.name <= hoy.isoformat())
    if not tandas:
        return print("No hay ninguna tanda pendiente para hoy.")
    generar.main(tandas[0], hoy.isoformat())
    tandas[0].rename(Path("scripts/blog/lotes") / tandas[0].name)
    ULTIMA.write_text(hoy.isoformat() + "\n")
    print("Publicada la tanda", tandas[0].name)


if __name__ == "__main__":
    main(datetime.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.date.today())
