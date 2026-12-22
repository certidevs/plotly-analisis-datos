"""Solución de la práctica 1: las ventas por categoría, en barras ordenadas.

Ejecuta la misma comprobación que practica_1.py, con las dos funciones hechas.

    uv run python 02-graficos-basicos/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_1 import leer_ventas  # noqa: E402


def importe_por_categoria(ventas: pd.DataFrame) -> pd.DataFrame:
    por_categoria = (
        ventas.groupby("categoria", as_index=False)["importe"]
        .sum()
        .sort_values("importe", ascending=False)
    )
    return por_categoria


def barras_categoria(por_categoria: pd.DataFrame):
    return px.bar(
        por_categoria,
        x="categoria",
        y="importe",
        labels={"categoria": "Categoría", "importe": "Importe vendido (€)"},
        title="Ropa y Accesorios llevan la mayor parte del importe",
    )


if __name__ == "__main__":
    ventas = leer_ventas()
    por_categoria = importe_por_categoria(ventas)

    assert list(por_categoria.columns) == ["categoria", "importe"], (
        f"Las columnas deben ser categoria e importe: {list(por_categoria.columns)}"
    )
    assert len(por_categoria) == 6, f"Hay 6 categorías, no {len(por_categoria)}"
    importes = por_categoria["importe"].tolist()
    assert importes == sorted(importes, reverse=True), (
        "Las filas deben ir de más importe a menos"
    )
    assert round(por_categoria["importe"].sum(), 2) == round(ventas["importe"].sum(), 2), (
        "La tabla no suma el total de ventas"
    )

    fig = barras_categoria(por_categoria)
    assert fig.data[0].type == "bar", "Usa px.bar"
    assert list(fig.data[0].x) == por_categoria["categoria"].tolist(), (
        "El eje x debe conservar el orden de la tabla"
    )
    assert fig.layout.title.text and len(fig.layout.title.text) > 10, (
        "El título debe decir una conclusión"
    )

    print("Práctica superada: las barras ordenadas dan bien")
