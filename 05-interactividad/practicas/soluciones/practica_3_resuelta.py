"""Solución de la práctica 3: la evolución mes a mes, animada.

Ejecuta la misma comprobación que practica_3.py, con las dos funciones hechas.

    uv run python 05-interactividad/practicas/soluciones/practica_3_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_3 import leer_ventas  # noqa: E402


def mensual_por_categoria(ventas: pd.DataFrame) -> pd.DataFrame:
    ventas = ventas.copy()
    ventas["mes"] = ventas["fecha"].dt.to_period("M").astype(str)
    return ventas.groupby(["mes", "categoria"], as_index=False)["importe"].sum()


def figura_animada(mensual: pd.DataFrame):
    return px.bar(
        mensual,
        x="categoria",
        y="importe",
        animation_frame="mes",
        labels={"categoria": "Categoría", "importe": "Importe vendido (€)"},
    )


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
