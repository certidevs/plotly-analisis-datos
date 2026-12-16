"""Solución de la práctica 1: un panel por canal.

Ejecuta la misma comprobación que practica_1.py, con las dos funciones hechas.

    uv run python 02-informes-interactivos/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_1 import leer_ventas  # noqa: E402


def ventas_por_mes_canal(ventas: pd.DataFrame) -> pd.DataFrame:
    ventas = ventas.copy()
    ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()
    return ventas.groupby(["mes", "canal"], as_index=False)["importe"].sum()


def figura_facetas(por_mes: pd.DataFrame):
    fig = px.line(
        por_mes,
        x="mes",
        y="importe",
        facet_col="canal",
        facet_col_wrap=3,
        labels={"mes": "Mes", "importe": "Ventas (€)", "canal": "Canal"},
    )
    fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))
    fig.update_layout(template="plotly_white", separators=",.")
    return fig


if __name__ == "__main__":
    ventas = leer_ventas()
    por_mes = ventas_por_mes_canal(ventas)
    assert {"mes", "canal", "importe"} <= set(por_mes.columns)
    assert len(por_mes) == 72
    assert round(por_mes["importe"].sum(), 2) == round(ventas["importe"].sum(), 2)

    fig = figura_facetas(por_mes)
    assert len(fig.data) == 3
    titulos = [a.text for a in fig.layout.annotations]
    assert len(titulos) == 3
    assert all("=" not in t for t in titulos)
    assert set(titulos) == {"App", "Tienda", "Web"}

    print("Práctica superada: las dos funciones dan bien")