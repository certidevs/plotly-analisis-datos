"""Solución de la práctica 1: las ventas mensuales por canal.

Ejecuta la misma comprobación que practica_1.py, con las dos funciones hechas.

    uv run python 01-introduccion-instalacion/practicas/soluciones/practica_1_resuelta.py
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
    por_mes = ventas.groupby(["mes", "canal"])["importe"].sum().unstack(fill_value=0)
    return por_mes.reset_index()


def figura_lineas(por_mes: pd.DataFrame):
    fig = px.line(
        por_mes,
        x="mes",
        y=["App", "Tienda", "Web"],
        labels={"mes": "Mes", "value": "Ventas (€)", "canal": "Canal"},
        title="Web lidera las ventas y la tienda se queda atrás",
    )
    fig.update_layout(separators=",.", template="plotly_white")
    return fig


if __name__ == "__main__":
    ventas = leer_ventas()
    por_mes = ventas_por_mes_canal(ventas)
    assert set(por_mes.columns) == {"mes", "App", "Tienda", "Web"}
    assert len(por_mes) == 24
    total = round(por_mes[["App", "Tienda", "Web"]].to_numpy().sum(), 2)
    assert total == round(ventas["importe"].sum(), 2)

    fig = figura_lineas(por_mes)
    assert {traza.name for traza in fig.data} == {"App", "Tienda", "Web"}
    assert fig.layout.title.text and len(fig.layout.title.text) > 10
    assert fig.layout.separators == ",."
    assert fig.layout.template is not None

    print("Práctica superada: las dos funciones dan bien")
