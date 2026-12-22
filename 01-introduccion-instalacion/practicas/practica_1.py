"""Práctica: las ventas mensuales por canal, con diseño.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto hasta el final del módulo 1:
gráficos de líneas, etiquetas, título, separadores y plantilla.

Cada función termina con una comprobación al final del fichero: cuando las dos
sean correctas, el script se ejecuta entero sin errores.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 01-introduccion-instalacion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas con la fecha leída como fecha."""
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def ventas_por_mes_canal(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por mes y una columna por canal.

    Agrupa por mes con `dt.to_period("M").dt.to_timestamp()` y por canal, suma
    el importe y pasa el canal de las filas a las columnas con `unstack`. El
    resultado lleva una columna `mes` y una columna por canal: App, Tienda y
    Web. Los canales que no vendieron un mes quedan con cero, no con un hueco.
    """
    raise NotImplementedError("Completa la función ventas_por_mes_canal")


def figura_lineas(por_mes: pd.DataFrame):
    """Dibuja una línea por canal con `px.line`.

    Debe llevar:
    - etiquetas en español: el mes, las ventas en euros y el canal;
    - un título que diga una conclusión, no el tema;
    - `separators=",."` para los números en formato español;
    - `template="plotly_white"`.

    La tabla es ancha, así que pasa la lista de las tres columnas de canal en
    `y`: sin ella, Plotly dibuja una sola línea.
    """
    raise NotImplementedError("Completa la función figura_lineas")


if __name__ == "__main__":
    ventas = leer_ventas()
    por_mes = ventas_por_mes_canal(ventas)
    assert set(por_mes.columns) == {"mes", "App", "Tienda", "Web"}, (
        f"Faltan columnas: {list(por_mes.columns)}"
    )
    assert len(por_mes) == 24, f"Hay 24 meses, no {len(por_mes)}"
    total = round(por_mes[["App", "Tienda", "Web"]].to_numpy().sum(), 2)
    assert total == round(ventas["importe"].sum(), 2), "Las filas no suman el total de ventas"

    fig = figura_lineas(por_mes)
    assert {traza.name for traza in fig.data} == {"App", "Tienda", "Web"}, (
        "Una línea por canal, con el nombre del canal"
    )
    assert fig.layout.title.text and len(fig.layout.title.text) > 10, (
        "El título debe decir una conclusión"
    )
    assert fig.layout.separators == ",.", "Fija separators=',.'"
    assert fig.layout.template is not None, "Usa template='plotly_white'"

    print("Práctica superada: las dos funciones dan bien")
