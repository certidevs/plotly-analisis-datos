"""Práctica: los colores, bajo tu control.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en la lección de colores y escalas:
paletas discretas con `color_discrete_map` y escalas continuas personalizadas.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 04-personalizacion/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

COLORES_CANAL = {"App": "#1f77b4", "Tienda": "#2ca02c", "Web": "#d62728"}

ESCALA_PERSONAL = [(0.0, "#ffffff"), (0.5, "#feb24c"), (1.0, "#006d2c")]


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def barras_por_canal(ventas: pd.DataFrame):
    """Barras del importe por canal con los colores de `COLORES_CANAL`.

    Usa `px.bar` con `x="canal"` y `y="importe"`, y pasa el diccionario
    `COLORES_CANAL` en `color_discrete_map`. Antes agrupa el importe por canal
    con `groupby`, para que haya una barra por canal y no una por fila. Cada
    canal debe quedar del color que le toca.
    """
    raise NotImplementedError("Completa la función barras_por_canal")


def dispersion_color_continuo(ventas: pd.DataFrame):
    """Un scatter con el color continuo de `ESCALA_PERSONAL`.

    Usa `px.scatter` con `x="unidades"`, `y="importe"` y `color="descuento"`,
    y pasa la lista `ESCALA_PERSONAL` en `color_continuous_scale`. La figura
    debe llevar la barra de color con sus tres extremos.
    """
    raise NotImplementedError("Completa la función dispersion_color_continuo")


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
