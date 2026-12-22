"""Solución de la práctica 2: qué se mueve junto con el importe, en un mapa de calor.

Ejecuta la misma comprobación que practica_2.py, con las dos funciones hechas.

    uv run python 03-graficos-avanzados/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_2 import COLUMNAS, leer_ventas  # noqa: E402


def matriz_correlacion(ventas: pd.DataFrame) -> pd.DataFrame:
    return ventas[COLUMNAS].corr()


def mapa_calor(matriz: pd.DataFrame):
    return px.imshow(
        matriz,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="El importe sigue casi paso a paso al precio",
    )


if __name__ == "__main__":
    ventas = leer_ventas()
    matriz = matriz_correlacion(ventas)

    assert list(matriz.columns) == COLUMNAS, f"Las columnas deben ser {COLUMNAS}"
    assert list(matriz.index) == COLUMNAS, f"Las filas deben ser {COLUMNAS}"
    assert [round(x, 6) for x in matriz.to_numpy().diagonal()] == [1.0] * 4, (
        "La diagonal de una correlación son unos"
    )
    valores = matriz.to_numpy()
    assert ((valores >= -1.000001) & (valores <= 1.000001)).all(), (
        "Las correlaciones van de -1 a 1"
    )

    fig = mapa_calor(matriz)
    assert fig.data[0].type == "heatmap", "Usa px.imshow"
    assert len(fig.data[0].z) == 4 and len(fig.data[0].z[0]) == 4, (
        "La matriz tiene 4 filas y 4 columnas"
    )
    assert fig.layout.title.text and len(fig.layout.title.text) > 10, (
        "El título debe decir una conclusión"
    )

    print("Práctica superada: el mapa de calor da bien")
