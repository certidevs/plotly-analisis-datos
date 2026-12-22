"""Práctica: qué se mueve junto con el importe, en un mapa de calor.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en la lección de mapas de calor:
correlación entre columnas y figura con `px.imshow`.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-graficos-avanzados/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

COLUMNAS = ["precio", "descuento", "unidades", "importe"]


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def matriz_correlacion(ventas: pd.DataFrame) -> pd.DataFrame:
    """La correlación entre las cuatro columnas de `COLUMNAS`.

    Quédate solo con esas columnas y pide la matriz de correlación con
    `corr()`. El resultado es una tabla cuadrada con una fila y una columna
    por variable.
    """
    raise NotImplementedError("Completa la función matriz_correlacion")


def mapa_calor(matriz: pd.DataFrame):
    """El mapa de calor de la matriz con `px.imshow`.

    Debe llevar `color_continuous_scale="RdBu_r"`, para que las correlaciones
    negativas vayan de un color y las positivas del otro, y un título que
    diga una conclusión, no el tema.
    """
    raise NotImplementedError("Completa la función mapa_calor")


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
