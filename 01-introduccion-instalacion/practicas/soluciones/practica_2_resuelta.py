"""Solución de la práctica 2: un gráfico de dispersión y su HTML.

Ejecuta la misma comprobación que practica_2.py, con las dos funciones hechas.

    uv run python 01-introduccion-instalacion/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_2 import leer_ventas  # noqa: E402


def figura_scatter(ventas: pd.DataFrame):
    return px.scatter(
        ventas,
        x="unidades",
        y="importe",
        color="canal",
        hover_name="producto",
        title="Casi todas las ventas son de una o dos unidades",
        template="plotly_white",
    )


def guardar_html(fig, ruta: str) -> Path:
    fig.write_html(ruta)
    return Path(ruta)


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
