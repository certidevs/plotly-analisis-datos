"""Solución de la práctica 1: elegir el gráfico que responde mejor.

Ejecuta la misma comprobación que practica_1.py, con las tres funciones hechas.

    uv run python 03-graficos-avanzados/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_1 import leer_ventas, resumen_productos  # noqa: E402


def top_productos(resumen: pd.DataFrame, n: int) -> pd.DataFrame:
    return resumen.nlargest(n, "importe")


def barras_top(top: pd.DataFrame):
    fig = px.bar(
        top,
        x="importe",
        y="producto",
        orientation="h",
        text_auto=",.0f",
        color="categoria",
        category_orders={"producto": top["producto"].tolist()},
        labels={"importe": "Importe (€)", "producto": "Producto", "categoria": "Categoría"},
    )
    fig.update_layout(separators=",.", template="plotly_white")
    return fig


def treemap_categorias(resumen: pd.DataFrame):
    fig = px.treemap(resumen, path=["categoria", "producto"], values="importe")
    fig.update_layout(template="plotly_white")
    return fig


if __name__ == "__main__":
    ventas = leer_ventas()
    resumen = resumen_productos(ventas)
    top = top_productos(resumen, 5)
    assert len(top) == 5
    assert top["importe"].is_monotonic_decreasing
    assert top.iloc[0]["importe"] == resumen["importe"].max()

    fig = barras_top(top)
    assert fig.data[0].orientation == "h"
    assert fig.layout.yaxis.categoryorder == "array"
    assert set(fig.layout.yaxis.categoryarray) == set(top["producto"])
    assert {traza.name for traza in fig.data} == set(top["categoria"].unique())

    fig_mapa = treemap_categorias(resumen)
    assert fig_mapa.data[0].type == "treemap"
    nodos = resumen["categoria"].nunique() + len(resumen)
    assert len(fig_mapa.data[0].labels) == nodos

    print("Práctica superada: las tres funciones dan bien")
