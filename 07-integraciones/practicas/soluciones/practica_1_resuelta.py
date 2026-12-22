"""Solución de la práctica 1: el catálogo, el coste y la figura del margen.

Ejecuta la misma comprobación que practica_1.py, con las tres funciones hechas.

    uv run python 07-integraciones/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura de los ficheros.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_1 import leer_productos, leer_ventas  # noqa: E402


def ventas_con_coste(ventas: pd.DataFrame, productos: pd.DataFrame) -> pd.DataFrame:
    coste = productos[["producto", "coste"]]
    return ventas.merge(coste, on="producto", how="left")


def margen_por_categoria(con_coste: pd.DataFrame) -> pd.DataFrame:
    con_coste = con_coste.copy()
    con_coste["coste_total"] = con_coste["unidades"] * con_coste["coste"]
    por_categoria = con_coste.groupby("categoria", as_index=False).agg(
        importe=("importe", "sum"),
        coste_total=("coste_total", "sum"),
    )
    por_categoria["margen"] = por_categoria["importe"] - por_categoria["coste_total"]
    return por_categoria[["categoria", "margen"]].sort_values(
        "margen", ascending=False
    )


def figura_margen(margen: pd.DataFrame):
    return px.bar(
        margen,
        x="categoria",
        y="margen",
        labels={"categoria": "Categoría", "margen": "Margen vendido (€)"},
        title="Todos los dejan margen; la ropa, el que más",
    )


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
