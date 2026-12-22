"""Práctica: elegir el gráfico que responde mejor.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas tres funciones con lo visto hasta el final del módulo 3:
barras ordenadas, treemap y cómo comprobar lo que dibuja Plotly.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 03-graficos-avanzados/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def resumen_productos(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por producto, con su categoría, sus unidades y su importe."""
    return ventas.groupby(["categoria", "producto"], as_index=False).agg(
        unidades=("unidades", "sum"),
        importe=("importe", "sum"),
    )


def top_productos(resumen: pd.DataFrame, n: int) -> pd.DataFrame:
    """Las n filas de mayor importe, de mayor a menor.

    Usa `nlargest`.
    """
    raise NotImplementedError("Completa la función top_productos")


def barras_top(top: pd.DataFrame):
    """Barras horizontales con `px.bar`, un color por categoría.

    Debe llevar `category_orders` para que el eje respete el orden de la
    tabla, y `text_auto` para escribir la cifra en cada barra.
    """
    raise NotImplementedError("Completa la función barras_top")


def treemap_categorias(resumen: pd.DataFrame):
    """Un rectángulo por categoría y, dentro, uno por producto.

    Usa `px.treemap` con la ruta categoría y producto y los importes como
    valores.
    """
    raise NotImplementedError("Completa la función treemap_categorias")


if __name__ == "__main__":
    ventas = leer_ventas()
    resumen = resumen_productos(ventas)
    top = top_productos(resumen, 5)
    assert len(top) == 5, f"Pidieron 5 productos, no {len(top)}"
    assert top["importe"].is_monotonic_decreasing, "Deben salir de mayor a menor"
    assert top.iloc[0]["importe"] == resumen["importe"].max(), "El primero es el que más vende"

    fig = barras_top(top)
    assert fig.data[0].orientation == "h", "Las barras van en horizontal"
    assert fig.layout.yaxis.categoryorder == "array", (
        "Fija el orden del eje con category_orders"
    )
    assert set(fig.layout.yaxis.categoryarray) == set(top["producto"]), (
        "El eje lleva los productos de la tabla"
    )
    assert {traza.name for traza in fig.data} == set(top["categoria"].unique()), (
        "Un color por categoría"
    )

    fig_mapa = treemap_categorias(resumen)
    assert fig_mapa.data[0].type == "treemap", "Usa px.treemap"
    nodos = resumen["categoria"].nunique() + len(resumen)
    assert len(fig_mapa.data[0].labels) == nodos, (
        f"El treemap tiene {nodos} cajas: una por categoría y otra por producto"
    )

    print("Práctica superada: las tres funciones dan bien")
