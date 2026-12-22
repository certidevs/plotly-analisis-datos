"""Solución de la práctica 2: una figura con título, ejes con formato y una anotación.

Ejecuta la misma comprobación que practica_2.py, con las dos funciones hechas.

    uv run python 04-personalizacion/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_2 import importe_por_ciudad, leer_ventas  # noqa: E402


def figura_ciudades(por_ciudad: pd.DataFrame):
    top = por_ciudad.iloc[0]
    fig = px.bar(
        por_ciudad,
        x="ciudad",
        y="importe",
        labels={"ciudad": "Ciudad", "importe": "Importe vendido (€)"},
        title="Madrid y Barcelona llevan la mayor parte del importe",
    )
    fig.update_layout(separators=",.")
    fig.add_annotation(
        x=top["ciudad"],
        y=top["importe"],
        text=f"{top['ciudad']}: la que más vende",
        showarrow=True,
        arrowhead=2,
        yshift=25,
    )
    return fig


if __name__ == "__main__":
    ventas = leer_ventas()
    por_ciudad = importe_por_ciudad(ventas)
    fig = figura_ciudades(por_ciudad)

    assert fig.data[0].type == "bar", "Usa px.bar"
    assert fig.layout.title.text and len(fig.layout.title.text) > 10, (
        "El título debe decir una conclusión"
    )
    assert fig.layout.separators == ",.", "Fija separators=',.'"
    assert fig.layout.xaxis.title.text, "El eje x lleva etiqueta"
    assert fig.layout.yaxis.title.text, "El eje y lleva etiqueta"

    anotaciones = fig.layout.annotations
    assert len(anotaciones) >= 1, "Falta la anotación"
    assert anotaciones[0].showarrow is True, "La anotación lleva flecha"
    assert anotaciones[0].text and len(anotaciones[0].text) > 5, (
        "La anotación dice qué ciudad vende más"
    )

    print("Práctica superada: el diseño completo da bien")
