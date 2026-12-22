"""Comprueba que los enlaces de los markdown apuntan a ficheros y carpetas reales.

Recorre todos los `.md` del repositorio, saca los enlaces relativos
(`[texto](ruta)`) y comprueba que el destino existe: carpeta si el enlace
acaba en `/`, fichero en caso contrario. Los enlaces a internet y las anclas
internas (`#...`) se ignoran.

Se ejecuta desde la carpeta del repositorio:

    uv run python scripts/comprobar_listas.py
"""

import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ENLACE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def destino_relativo(md: Path, enlace: str) -> Path | None:
    """La ruta del destino relativa al repositorio, o None si no se comprueba."""
    enlace = enlace.split("#", 1)[0].strip()
    if not enlace or enlace.startswith(("http://", "https://", "mailto:")):
        return None
    return (md.parent / enlace).resolve()


def comprobar() -> list:
    rotos = []
    for md in sorted(RAIZ.rglob("*.md")):
        if ".venv" in md.parts or "_archive" in md.parts:
            continue
        texto = md.read_text(encoding="utf-8")
        for enlace in ENLACE.findall(texto):
            destino = destino_relativo(md, enlace)
            if destino is None:
                continue
            if not destino.exists():
                relativo = md.relative_to(RAIZ)
                rotos.append(f"{relativo}: {enlace} (no existe {destino})")
    rotos += comprobar_carpetas_listadas()
    return rotos


def comprobar_carpetas_listadas() -> list:
    """Cada carpeta de lección y de prácticas debe aparecer en su README."""
    faltan = []
    for modulo in sorted(RAIZ.glob("0*/")):
        readme = modulo / "README.md"
        if not readme.exists():
            continue
        texto = readme.read_text(encoding="utf-8")
        carpetas = [d for d in sorted(modulo.iterdir()) if d.is_dir()]
        for carpeta in carpetas:
            if carpeta.name not in texto:
                faltan.append(
                    f"{modulo.name}/README.md: no menciona la carpeta {carpeta.name}/"
                )
    return faltan


if __name__ == "__main__":
    rotos = comprobar()
    if rotos:
        print("Enlaces rotos:")
        for roto in rotos:
            print(f"  {roto}")
        sys.exit(1)
    print("Listo: todos los enlaces de los markdown apuntan a ficheros reales")
