"""Práctica: la evolución mes a mes, animada.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en la lección de animaciones:
`animation_frame` y sus fotogramas.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-interactividad/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas con la fecha leída como fecha."""
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def mensual_por_categoria(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por mes y categoría, con el importe vendido.

    Añade una columna `mes` con `dt.to_period("M").astype(str)`, que deja el
    mes como texto, del 2024-01 al 2025-12. Agrupa por `mes` y `categoria`,
    suma `importe` y devuelve una tabla con esas tres columnas.
    """
    raise NotImplementedError("Completa la función mensual_por_categoria")


def figura_animada(mensual: pd.DataFrame):
    """Barras por categoría con un fotograma por mes.

    Usa `px.bar` con `x="categoria"`, `y="importe"` y
    `animation_frame="mes"`. La figura lleva su deslizador de meses sin
    tocar nada más.
    """
    raise NotImplementedError("Completa la función figura_animada")


if __name__ == "__main__":
    ventas = leer_ventas()
    mensual = mensual_por_categoria(ventas)

    assert list(mensual.columns) == ["mes", "categoria", "importe"], (
        f"Las columnas deben ser mes, categoria e importe: {list(mensual.columns)}"
    )
    assert len(mensual) == 144, (
        f"Hay 24 meses por 6 categorías, 144 filas, no {len(mensual)}"
    )
    assert round(mensual["importe"].sum(), 2) == round(ventas["importe"].sum(), 2), (
        "La tabla no suma el total de ventas"
    )

    fig = figura_animada(mensual)
    assert len(fig.frames) == 24, f"Hay 24 fotogramas, uno por mes: {len(fig.frames)}"
    assert len(fig.layout.sliders) == 1, "La figura lleva su deslizador de meses"
    assert fig.frames[0].name, "Cada fotograma lleva el nombre de su mes"

    print("Práctica superada: la animación da bien")
