"""Práctica: los importes de cada día de la semana, en cajas.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en la lección de diagramas de caja
y de violín: comparar una variable numérica entre grupos.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 02-graficos-basicos/practicas/practica_3.py

La solución está en soluciones/practica_3_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"

DIAS = {0: "Lunes", 1: "Martes", 2: "Miércoles", 3: "Jueves",
        4: "Viernes", 5: "Sábado", 6: "Domingo"}


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas con la fecha leída como fecha."""
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def ventas_por_dia(ventas: pd.DataFrame) -> pd.DataFrame:
    """Las ventas con una columna `dia` con el nombre en español.

    Usa `dt.dayofweek`, que va de 0 (lunes) a 6 (domingo), y el diccionario
    `DIAS` de este fichero para pasar el número al nombre.
    """
    raise NotImplementedError("Completa la función ventas_por_dia")


def cajas_por_dia(por_dia: pd.DataFrame):
    """Una caja por día de la semana con `px.box`.

    Debe llevar `x="dia"` e `y="importe"`, una caja por día y etiquetas en
    español para los dos ejes. Los siete días han de quedar en el eje x.
    """
    raise NotImplementedError("Completa la función cajas_por_dia")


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
