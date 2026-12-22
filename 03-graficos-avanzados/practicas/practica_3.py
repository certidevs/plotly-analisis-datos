"""Práctica: las ventas por canal y categoría, en un sunburst.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en la lección de gráficos
jerárquicos: una jerarquía de dos niveles y su sunburst.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-graficos-avanzados/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def jerarquia(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por pareja canal y categoría, con el importe vendido.

    Agrupa por `canal` y `categoria`, suma `importe` y devuelve una tabla con
    las columnas `canal`, `categoria` e `importe`.
    """
    raise NotImplementedError("Completa la función jerarquia")


def sunburst_de_jerarquia(jerarquia: pd.DataFrame):
    """El sunburst de la jerarquía con `px.sunburst`.

    Debe llevar `path=["canal", "categoria"]` y `values="importe"`, para que
    cada sector pese lo que vendió esa pareja. El título tiene que decir una
    conclusión, no el tema.
    """
    raise NotImplementedError("Completa la función sunburst_de_jerarquia")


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
