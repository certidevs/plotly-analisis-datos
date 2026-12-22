"""Solución de la práctica 3: las ventas por canal y categoría, en un sunburst.

Ejecuta la misma comprobación que practica_3.py, con las dos funciones hechas.

    uv run python 03-graficos-avanzados/practicas/soluciones/practica_3_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_3 import leer_ventas  # noqa: E402


def jerarquia(ventas: pd.DataFrame) -> pd.DataFrame:
    return (
        ventas.groupby(["canal", "categoria"], as_index=False)["importe"]
        .sum()
    )


def sunburst_de_jerarquia(jerarquia: pd.DataFrame):
    return px.sunburst(
        jerarquia,
        path=["canal", "categoria"],
        values="importe",
        title="La ropa pesa lo mismo en los tres canales",
    )


if __name__ == "__main__":
    ventas = leer_ventas()
    jer = jerarquia(ventas)

    assert list(jer.columns) == ["canal", "categoria", "importe"], (
        f"Las columnas deben ser canal, categoria e importe: {list(jer.columns)}"
    )
    assert round(jer["importe"].sum(), 2) == round(ventas["importe"].sum(), 2), (
        "La jerarquía no suma el total de ventas"
    )
    assert len(jer) == jer.groupby(["canal", "categoria"]).ngroups, (
        "Una fila por pareja canal y categoría"
    )

    fig = sunburst_de_jerarquia(jer)
    assert fig.data[0].type == "sunburst", "Usa px.sunburst"
    # Un sector por cada nivel: los 3 canales y las 18 parejas.
    assert len(fig.data[0].labels) == 21, (
        f"Hay 21 sectores (3 canales + 18 parejas), no {len(fig.data[0].labels)}"
    )
    assert fig.layout.title.text and len(fig.layout.title.text) > 10, (
        "El título debe decir una conclusión"
    )

    print("Práctica superada: el sunburst da bien")
