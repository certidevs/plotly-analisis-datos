"""Práctica: el catálogo, el coste y la figura del margen.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv` y
`datos/productos.csv`) y resuelve estas tres funciones con lo visto en la
lección de integración con Pandas: unir tablas con `merge`, calcular columnas
y dibujar el resultado.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 07-integraciones/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def leer_productos() -> pd.DataFrame:
    """Devuelve el catálogo tal cual sale del fichero."""
    return pd.read_csv(DATOS / "productos.csv")


def ventas_con_coste(ventas: pd.DataFrame, productos: pd.DataFrame) -> pd.DataFrame:
    """Las ventas con una columna `coste`, el coste unitario de cada producto.

    Une las ventas con el catálogo con `merge` por el nombre del producto,
    quédate solo con la columna `coste` del catálogo y añade esa columna a
    las ventas. Ninguna fila se queda sin coste.
    """
    raise NotImplementedError("Completa la función ventas_con_coste")


def margen_por_categoria(con_coste: pd.DataFrame) -> pd.DataFrame:
    """Una fila por categoría, con el margen vendido.

    El coste de cada fila es `unidades` por `coste`. Agrupa por `categoria`,
    suma el importe y el coste, y devuelve una tabla con las columnas
    `categoria` y `margen`, esta última importe menos coste, de más margen a
    menos.
    """
    raise NotImplementedError("Completa la función margen_por_categoria")


def figura_margen(margen: pd.DataFrame):
    """Barras del margen por categoría con `px.bar`.

    Debe llevar `x="categoria"`, `y="margen"`, etiquetas en español para los
    dos ejes y un título que diga una conclusión, no el tema.
    """
    raise NotImplementedError("Completa la función figura_margen")


if __name__ == "__main__":
    ventas = leer_ventas()
    productos = leer_productos()

    con_coste = ventas_con_coste(ventas, productos)
    assert len(con_coste) == len(ventas), "El merge no puede perder ni duplicar filas"
    assert "coste" in con_coste.columns, "Falta la columna coste"
    assert con_coste["coste"].notna().all(), "Ninguna fila se queda sin coste"

    margen = margen_por_categoria(con_coste)
    assert list(margen.columns) == ["categoria", "margen"], (
        f"Las columnas deben ser categoria y margen: {list(margen.columns)}"
    )
    assert len(margen) == 6, f"Hay 6 categorías, no {len(margen)}"
    margen_esperado = round(
        (con_coste["importe"] - con_coste["unidades"] * con_coste["coste"]).sum(), 2
    )
    assert round(margen["margen"].sum(), 2) == margen_esperado, (
        "El margen total no cuadra con el cálculo independiente"
    )
    assert margen["margen"].is_monotonic_decreasing, (
        "Las filas van de más margen a menos"
    )

    fig = figura_margen(margen)
    assert fig.data[0].type == "bar", "Usa px.bar"
    assert len(fig.data[0].x) == 6, "Una barra por categoría"
    assert list(fig.data[0].y) == margen["margen"].tolist(), (
        "Las barras llevan el margen de la tabla"
    )
    assert fig.layout.title.text and len(fig.layout.title.text) > 10, (
        "El título debe decir una conclusión"
    )

    print("Práctica superada: el margen por categoría da bien")
