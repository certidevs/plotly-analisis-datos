"""Práctica: la distribución de los importes, por canal.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en la lección de histogramas:
distribución de una variable numérica y color por categoría.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-graficos-basicos/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def histograma_canal(ventas: pd.DataFrame):
    """Un histograma de `importe` con una traza por canal.

    Usa `px.histogram` con `x="importe"`, `color="canal"` y `nbins=30`. Los
    tres canales deben quedar en la leyenda con su nombre.
    """
    raise NotImplementedError("Completa la función histograma_canal")


def filas_por_canal(fig) -> dict:
    """Cuántas líneas de venta hay detrás de cada histograma.

    Cada traza del histograma guarda en `x` un importe por cada fila de venta
    de su canal. Cuenta cuántos valores hay en `x` por traza y devuelve un
    diccionario con el nombre de cada canal y su número de filas.
    """
    raise NotImplementedError("Completa la función filas_por_canal")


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
