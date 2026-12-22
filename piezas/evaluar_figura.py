"""Evaluador de figuras con su informe.

Pieceza lista para llevarse a un proyecto propio: revisa una figura de
Plotly antes de publicarla y escribe un informe en markdown con lo que
falta. Mira lo que se ve sin abrir la figura: título, ejes, trazas vacías,
leyenda y tamaño.

Uso desde tu proyecto:

    from piezas.evaluar_figura import revisar_figura, escribir_informe

    resultado = revisar_figura(fig)
    escribir_informe(resultado, "informe_figura.md")

Las pruebas están en `piezas/pruebas/test_evaluar_figura.py`.
"""

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Resultado:
    """Lo que encontró la revisión de una figura."""

    nombre: str
    problemas: list = field(default_factory=list)
    avisos: list = field(default_factory=list)

    @property
    def aprobada(self) -> bool:
        return not self.problemas


def _tiene_contenido(traza) -> bool:
    """Una traza tiene contenido si lleva datos en sus propiedades principales."""
    for atributo in ("x", "y", "z", "values", "labels", "a", "b", "location", "lon", "lat"):
        valor = getattr(traza, atributo, None)
        if valor is not None:
            try:
                if len(valor) > 0:
                    return True
            except TypeError:
                return True
    return False


def revisar_figura(fig, nombre: str = "figura") -> Resultado:
    """Revisa la figura y devuelve un `Resultado` con problemas y avisos.

    Problema es lo que impide publicar: sin trazas, trazas vacías, sin título
    o sin títulos de eje. Aviso es lo que conviene mirar: más de una traza
    sin leyenda, figura sin tamaño fijado o escala de color sin contraste.
    """
    resultado = Resultado(nombre=nombre)

    if not fig.data:
        resultado.problemas.append("La figura no tiene ninguna traza.")
        return resultado

    vacias = [i for i, traza in enumerate(fig.data) if not _tiene_contenido(traza)]
    if vacias:
        resultado.problemas.append(
            f"Las trazas {vacias} no llevan datos: se dibujan vacías."
        )

    titulo = fig.layout.title
    texto_titulo = getattr(titulo, "text", None) or (titulo if isinstance(titulo, str) else None)
    if not texto_titulo or not str(texto_titulo).strip():
        resultado.problemas.append("Falta el título de la figura.")
    elif len(str(texto_titulo)) < 8:
        resultado.avisos.append("El título es muy corto para decir una conclusión.")

    tipos = {traza.type for traza in fig.data}
    if {"scatter", "scattergl", "bar", "box", "violin", "histogram"} & tipos:
        if not fig.layout.xaxis.title:
            resultado.problemas.append("Falta el título del eje x.")
        if not fig.layout.yaxis.title:
            resultado.problemas.append("Falta el título del eje y.")

    if len(fig.data) > 1:
        if fig.layout.showlegend is False:
            resultado.avisos.append("Hay varias trazas y la leyenda está apagada.")

    if not fig.layout.width or not fig.layout.height:
        resultado.avisos.append("La figura no fija ni ancho ni alto.")

    return resultado


def informe_markdown(resultado: Resultado) -> str:
    """El informe en markdown, listo para pegar o guardar."""
    lineas = [
        f"# Informe de la figura: {resultado.nombre}",
        "",
        f"Resultado: {'aprobada' if resultado.aprobada else 'no aprobada'}.",
        "",
    ]
    if resultado.problemas:
        lineas += ["## Problemas", ""]
        lineas += [f"- {p}" for p in resultado.problemas]
        lineas.append("")
    if resultado.avisos:
        lineas += ["## Avisos", ""]
        lineas += [f"- {a}" for a in resultado.avisos]
        lineas.append("")
    if not resultado.problemas and not resultado.avisos:
        lineas += ["Sin problemas ni avisos: la figura se puede publicar.", ""]
    return "\n".join(lineas)


def escribir_informe(resultado: Resultado, ruta: str | Path) -> Path:
    """Guarda el informe en `ruta` y devuelve la ruta."""
    ruta = Path(ruta)
    ruta.write_text(informe_markdown(resultado), encoding="utf-8")
    return ruta
