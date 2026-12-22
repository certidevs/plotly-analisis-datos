"""Práctica: un gráfico de dispersión y su HTML.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en el módulo 1: `px.scatter` con
color y recuadro emergente, plantilla y `write_html`.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-introduccion-instalacion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def figura_scatter(ventas: pd.DataFrame):
    """Un punto por línea de venta con `px.scatter`.

    Debe llevar:
    - `x="unidades"` e `y="importe"`;
    - `color="canal"`, una traza por canal;
    - `hover_name="producto"`, para leer el producto al pasar el ratón;
    - un título que diga una conclusión, no el tema;
    - `template="plotly_white"`.
    """
    raise NotImplementedError("Completa la función figura_scatter")


def guardar_html(fig, ruta: str) -> Path:
    """Guarda la figura en `ruta` con `fig.write_html` y devuelve la ruta."""
    raise NotImplementedError("Completa la función guardar_html")


if __name__ == "__main__":
    ventas = leer_ventas()
    fig = figura_scatter(ventas)

    assert len(fig.data) == 3, f"Hay 3 canales, así que 3 trazas, no {len(fig.data)}"
    assert {traza.name for traza in fig.data} == {"App", "Tienda", "Web"}, (
        "Una traza por canal, con el nombre del canal"
    )
    assert fig.layout.title.text and len(fig.layout.title.text) > 10, (
        "El título debe decir una conclusión"
    )
    assert fig.layout.template is not None, "Usa template='plotly_white'"
    assert fig.data[0].hovertext is not None, "Añade hover_name='producto'"

    destino = guardar_html(fig, "ventas_scatter.html")
    assert Path(destino).exists(), "El fichero HTML no se ha creado"
    contenido = Path(destino).read_text(encoding="utf-8")
    assert len(contenido) > 1000, "El HTML está vacío o no lleva la figura"
    assert "plotly" in contenido.lower(), "El HTML no lleva dentro la figura de Plotly"

    print("Práctica superada: el scatter y su HTML dan bien")
