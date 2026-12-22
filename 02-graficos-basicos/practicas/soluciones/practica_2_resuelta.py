"""Solución de la práctica 2: la distribución de los importes, por canal.

Ejecuta la misma comprobación que practica_2.py, con las dos funciones hechas.

    uv run python 02-graficos-basicos/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_2 import leer_ventas  # noqa: E402


def histograma_canal(ventas: pd.DataFrame):
    return px.histogram(ventas, x="importe", color="canal", nbins=30)


def filas_por_canal(fig) -> dict:
    return {traza.name: len(traza.x) for traza in fig.data}


if __name__ == "__main__":
    ventas = leer_ventas()
    fig = histograma_canal(ventas)

    assert len(fig.data) == 3, f"Hay 3 canales, así que 3 trazas, no {len(fig.data)}"
    assert all(traza.type == "histogram" for traza in fig.data), "Usa px.histogram"
    assert {traza.name for traza in fig.data} == {"App", "Tienda", "Web"}, (
        "Una traza por canal, con el nombre del canal"
    )
    assert len(fig.data[0].x) > 0, "El histograma debe tener barras"

    esperadas = ventas["canal"].value_counts().to_dict()
    cuentas = filas_por_canal(fig)
    assert set(cuentas) == set(esperadas), f"Faltan canales: {list(cuentas)}"
    for canal, esperada in esperadas.items():
        assert cuentas[canal] == esperada, (
            f"El canal {canal} tiene {cuentas[canal]} filas y deberían ser {esperada}"
        )

    print("Práctica superada: el histograma por canal da bien")
