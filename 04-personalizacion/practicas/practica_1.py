"""Práctica: un panel por canal.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en la lección de subplots: facetas
con `facet_col` y la limpieza de los títulos de las facetas.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 04-personalizacion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas con la fecha leída como fecha."""
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def ventas_por_mes_canal(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por mes y canal, con el importe vendido.

    Usa `dt.to_period("M").dt.to_timestamp()` para tener una fila por mes y
    `groupby` por canal y mes. Devuelve una tabla con las columnas `mes`,
    `canal` e `importe`.
    """
    raise NotImplementedError("Completa la función ventas_por_mes_canal")


def figura_facetas(por_mes: pd.DataFrame):
    """Un panel por canal con `px.line` y `facet_col`.

    Debe llevar:
    - `facet_col_wrap=3`, para que los tres paneles queden en una fila;
    - los títulos limpiados con `for_each_annotation`, de modo que digan solo
      el nombre del canal, sin `canal=` delante;
    - etiquetas en español para el mes, las ventas y el canal;
    - `template="plotly_white"`.
    """
    raise NotImplementedError("Completa la función figura_facetas")


if __name__ == "__main__":
    ventas = leer_ventas()
    por_mes = ventas_por_mes_canal(ventas)
    assert {"mes", "canal", "importe"} <= set(por_mes.columns), (
        f"Faltan columnas: {list(por_mes.columns)}"
    )
    assert len(por_mes) == 72, f"Hay 72 filas (3 canales por 24 meses), no {len(por_mes)}"
    assert round(por_mes["importe"].sum(), 2) == round(ventas["importe"].sum(), 2), (
        "La tabla no suma el total de ventas"
    )

    fig = figura_facetas(por_mes)
    assert len(fig.data) == 3, f"Hay 3 paneles, es decir 3 trazas, no {len(fig.data)}"
    titulos = [a.text for a in fig.layout.annotations]
    assert len(titulos) == 3, "Un título por panel"
    assert all("=" not in t for t in titulos), (
        f"Los títulos deben decir solo el canal: {titulos}"
    )
    assert set(titulos) == {"App", "Tienda", "Web"}, "Un panel por canal"

    print("Práctica superada: las dos funciones dan bien")
