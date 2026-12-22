"""Solución de la práctica 3: los importes de cada día de la semana, en cajas.

Ejecuta la misma comprobación que practica_3.py, con las dos funciones hechas.

    uv run python 02-graficos-basicos/practicas/soluciones/practica_3_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_3 import DIAS, leer_ventas  # noqa: E402


def ventas_por_dia(ventas: pd.DataFrame) -> pd.DataFrame:
    por_dia = ventas.copy()
    por_dia["dia"] = por_dia["fecha"].dt.dayofweek.map(DIAS)
    return por_dia


def cajas_por_dia(por_dia: pd.DataFrame):
    return px.box(
        por_dia,
        x="dia",
        y="importe",
        labels={"dia": "Día de la semana", "importe": "Importe (€)"},
        category_orders={"dia": list(DIAS.values())},
    )


if __name__ == "__main__":
    ventas = leer_ventas()
    por_dia = ventas_por_dia(ventas)

    assert "dia" in por_dia.columns, "Falta la columna dia"
    assert set(por_dia["dia"]) == set(DIAS.values()), (
        f"Los días deben ser {sorted(DIAS.values())}"
    )
    assert len(por_dia) == len(ventas), "No puede perder ni duplicar filas"

    fig = cajas_por_dia(por_dia)
    assert fig.data[0].type == "box", "Usa px.box"
    assert len(set(fig.data[0].x)) == 7, f"Hay 7 días en el eje x: {len(set(fig.data[0].x))}"
    assert len(fig.data[0].y) == len(ventas), "Un importe por cada línea de venta"

    print("Práctica superada: las cajas por día dan bien")
