"""Práctica: las ventas por categoría, en barras ordenadas.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en la lección de gráficos de barras:
groupby, barras ordenadas y cómo comprobar lo que dibuja Plotly.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-graficos-basicos/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def importe_por_categoria(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por categoría, con el importe vendido, de más a menos.

    Agrupa por `categoria`, suma `importe` con `groupby` y ordena el resultado
    con `sort_values`. Devuelve una tabla con las columnas `categoria` e
    `importe`.
    """
    raise NotImplementedError("Completa la función importe_por_categoria")


def barras_categoria(por_categoria: pd.DataFrame):
    """Barras verticales con `px.bar`, una por categoría.

    La tabla ya viene ordenada, así que pásala tal cual: el eje x debe guardar
    ese orden. Lleva etiquetas en español para el eje y y un título que diga
    una conclusión, no el tema.
    """
    raise NotImplementedError("Completa la función barras_categoria")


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
