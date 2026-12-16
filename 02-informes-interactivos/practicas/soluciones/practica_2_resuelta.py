"""Solución de la práctica 2: un menú por canal y botones de periodo.

Ejecuta la misma comprobación que practica_2.py, con las tres funciones hechas.

    uv run python 02-informes-interactivos/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_2 import leer_ventas  # noqa: E402


def ventas_por_dia_canal(ventas: pd.DataFrame) -> pd.DataFrame:
    return ventas.groupby(["fecha", "canal"], as_index=False)["importe"].sum()


def figura_menu(por_dia: pd.DataFrame):
    fig = px.line(
        por_dia,
        x="fecha",
        y="importe",
        color="canal",
        title="Ventas diarias",
        labels={"fecha": "Día", "importe": "Ventas (€)", "canal": "Canal"},
    )
    fig.update_layout(template="plotly_white", separators=",.")
    canales = [traza.name for traza in fig.data]
    botones = [dict(label="Todos los canales", method="update",
                    args=[{"visible": True}, {"title.text": "Ventas diarias"}])]
    botones += [dict(label=c, method="update",
                     args=[{"visible": [n == c for n in canales]},
                           {"title.text": f"Ventas diarias en {c}"}])
                for c in canales]
    menu = dict(type="dropdown", buttons=botones, x=1, y=1.15, xanchor="right")
    fig.update_layout(updatemenus=[menu])
    return fig


def con_periodo(fig):
    fig.update_xaxes(
        rangeselector=dict(buttons=[
            dict(count=6, label="6 meses", step="month", stepmode="backward"),
            dict(count=1, label="1 año", step="year", stepmode="backward"),
            dict(step="all", label="Todo"),
        ]),
        rangeslider_visible=True,
    )
    return fig


if __name__ == "__main__":
    ventas = leer_ventas()
    por_dia = ventas_por_dia_canal(ventas)
    assert {"fecha", "canal", "importe"} <= set(por_dia.columns)
    assert len(por_dia) == ventas.groupby(["fecha", "canal"]).ngroups

    fig = figura_menu(por_dia)
    assert len(fig.data) == 3
    assert fig.layout.updatemenus is not None
    menu = fig.layout.updatemenus[0]
    assert menu.type == "dropdown"
    assert len(menu.buttons) == 4
    assert menu.buttons[0].label == "Todos los canales"

    fig = con_periodo(fig)
    selector = fig.layout.xaxis.rangeselector
    assert selector is not None
    assert len(selector.buttons) == 3
    assert fig.layout.xaxis.rangeslider.visible

    print("Práctica superada: las tres funciones dan bien")