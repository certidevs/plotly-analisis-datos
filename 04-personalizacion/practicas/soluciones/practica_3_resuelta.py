"""Solución de la práctica 3: los colores, bajo tu control.

Ejecuta la misma comprobación que practica_3.py, con las dos funciones hechas.

    uv run python 04-personalizacion/practicas/soluciones/practica_3_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_3 import COLORES_CANAL, ESCALA_PERSONAL, leer_ventas  # noqa: E402


def barras_por_canal(ventas: pd.DataFrame):
    return px.bar(
        ventas.groupby("canal", as_index=False)["importe"].sum(),
        x="canal",
        y="importe",
        color="canal",
        color_discrete_map=COLORES_CANAL,
    )


def dispersion_color_continuo(ventas: pd.DataFrame):
    return px.scatter(
        ventas,
        x="unidades",
        y="importe",
        color="descuento",
        color_continuous_scale=ESCALA_PERSONAL,
    )


if __name__ == "__main__":
    ventas = leer_ventas()

    fig = barras_por_canal(ventas)
    assert len(fig.data) == 3, f"Hay 3 canales, así que 3 trazas, no {len(fig.data)}"
    pintados = {traza.name: traza.marker.color for traza in fig.data}
    assert pintados == COLORES_CANAL, (
        f"Los canales deben quedar {COLORES_CANAL}, no {pintados}"
    )

    fig2 = dispersion_color_continuo(ventas)
    assert fig2.data[0].type in ("scatter", "scattergl"), "Usa px.scatter"
    escala = fig2.layout.coloraxis.colorscale
    assert len(escala) == 3, f"La escala personalizada tiene 3 extremos: {len(escala)}"
    assert fig2.layout.coloraxis is not None, "La figura lleva barra de color"

    print("Práctica superada: los colores dan bien")
