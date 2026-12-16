"""Solución de la práctica 2: el recuadro al pasar el ratón y el dato principal.

Ejecuta la misma comprobación que practica_2.py, con las dos funciones hechas.

    uv run python 01-primeros-graficos/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_2 import leer_ventas  # noqa: E402


def resumen_productos(ventas: pd.DataFrame) -> pd.DataFrame:
    return ventas.groupby(["categoria", "producto"], as_index=False).agg(
        unidades=("unidades", "sum"),
        importe=("importe", "sum"),
    )


def figura_productos(resumen: pd.DataFrame):
    fig = px.scatter(
        resumen,
        x="unidades",
        y="importe",
        color="categoria",
        hover_name="producto",
        hover_data={"unidades": ":,", "importe": ":,.2f", "categoria": False},
        labels={"unidades": "Unidades vendidas", "importe": "Ventas (€)"},
    )
    fig.update_layout(separators=",.", template="plotly_white")
    top = resumen.loc[resumen["importe"].idxmax()]
    fig.add_annotation(
        x=top["unidades"],
        y=top["importe"],
        text=f"Más vendido: {top['producto']}",
        yshift=18,
    )
    return fig


if __name__ == "__main__":
    ventas = leer_ventas()
    resumen = resumen_productos(ventas)
    assert len(resumen) == ventas["producto"].nunique()
    assert round(resumen["importe"].sum(), 2) == round(ventas["importe"].sum(), 2)
    assert {"categoria", "producto", "unidades", "importe"} <= set(resumen.columns)

    fig = figura_productos(resumen)
    assert all(traza.hovertext is not None for traza in fig.data)
    assert sum(len(traza.hovertext) for traza in fig.data) == len(resumen)
    assert len(fig.layout.annotations) == 1
    assert "Más vendido" in fig.layout.annotations[0].text
    assert fig.layout.xaxis.title.text == "Unidades vendidas"
    assert fig.layout.yaxis.title.text == "Ventas (€)"

    print("Práctica superada: las dos funciones dan bien")