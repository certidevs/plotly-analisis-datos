"""Práctica: un menú por canal y botones de periodo.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas tres funciones con lo visto en las lecciones de sliders y
dropdowns, y de rangeslider: `updatemenus` y `rangeselector`.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-interactividad/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas con la fecha leída como fecha."""
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def ventas_por_dia_canal(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por día y canal, con el importe vendido.

    Agrupa por fecha y canal y suma el importe. Devuelve una tabla con las
    columnas `fecha`, `canal` e `importe`.
    """
    raise NotImplementedError("Completa la función ventas_por_dia_canal")


def figura_menu(por_dia: pd.DataFrame):
    """Una línea por canal con un menú desplegable para elegirlo.

    Dibuja con `px.line` (la tabla es larga: `x="fecha"`, `y="importe"` y
    `color="canal"`) y añade un menú (`type="dropdown"`) con `updatemenus`.
    El menú lleva un botón por canal más el botón inicial
    `"Todos los canales"`, que vuelve a encender las tres líneas. Cada botón
    cambia la visibilidad de las trazas con `method="update"`.
    """
    raise NotImplementedError("Completa la función figura_menu")


def con_periodo(fig):
    """Añade botones de periodo y la barra inferior al gráfico.

    Con `update_xaxes`, un `rangeselector` con tres botones (6 meses, 1 año y
    Todo) y `rangeslider_visible=True`.
    """
    raise NotImplementedError("Completa la función con_periodo")


if __name__ == "__main__":
    ventas = leer_ventas()
    por_dia = ventas_por_dia_canal(ventas)
    assert {"fecha", "canal", "importe"} <= set(por_dia.columns), (
        f"Faltan columnas: {list(por_dia.columns)}"
    )
    assert len(por_dia) == ventas.groupby(["fecha", "canal"]).ngroups, (
        "Una fila por día y canal"
    )

    fig = figura_menu(por_dia)
    assert len(fig.data) == 3, "Una línea por canal"
    assert fig.layout.updatemenus is not None, "Añade el menú con updatemenus"
    menu = fig.layout.updatemenus[0]
    assert menu.type == "dropdown", "El menú es de tipo dropdown"
    assert len(menu.buttons) == 4, f"Un botón por canal más el inicial: 4, no {len(menu.buttons)}"
    assert menu.buttons[0].label == "Todos los canales", "El primer botón es el inicial"

    fig = con_periodo(fig)
    selector = fig.layout.xaxis.rangeselector
    assert selector is not None, "Añade el rangeselector con update_xaxes"
    assert len(selector.buttons) == 3, "Tres botones de periodo"
    assert fig.layout.xaxis.rangeslider.visible, "La barra inferior debe verse"

    print("Práctica superada: las tres funciones dan bien")
