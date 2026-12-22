"""Práctica: publicar sin peso de más.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas tres funciones con lo visto en la lección de exportar y
publicar: agregar antes de dibujar, cargar plotly.js una sola vez por página y
medir el resultado.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 07-integraciones/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import os
from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas con la fecha leída como fecha."""
    return pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])


def figura_cruda(ventas: pd.DataFrame):
    """Un punto por línea de venta con `px.scatter`.

    Eje x la fecha, eje y el importe y un color por ciudad. No agregues nada:
    esta figura existe para pesar.
    """
    raise NotImplementedError("Completa la función figura_cruda")


def figura_agregada(ventas: pd.DataFrame):
    """Una línea por ciudad con las ventas de cada mes.

    Agrupa antes de dibujar: fecha a mes con
    `dt.to_period("M").dt.to_timestamp()`, suma por ciudad y mes y dibuja con
    `px.line` (tabla larga: `x="mes"`, `y="importe"`, `color="ciudad"`).
    """
    raise NotImplementedError("Completa la función figura_agregada")


def pagina_dos_graficos(fig_uno, fig_dos, ruta: str) -> None:
    """Escribe una página HTML con las dos figuras.

    El primer gráfico incluye plotly.js con `to_html(full_html=False,
    include_plotlyjs=True)` y el segundo solo su parte
    (`include_plotlyjs=False`), envueltas en `<html><body>` y guardadas en
    `ruta` con codificación utf-8.
    """
    raise NotImplementedError("Completa la función pagina_dos_graficos")


if __name__ == "__main__":
    ventas = leer_ventas()

    crudo = figura_cruda(ventas)
    agregada = figura_agregada(ventas)
    assert sum(len(traza.x) for traza in crudo.data) == len(ventas), "Un punto por línea de venta"
    assert len(agregada.data) == 10, "Una línea por ciudad"

    crudo.write_html("ventas_crudas.html", include_plotlyjs="cdn")
    agregada.write_html("ventas_mensuales.html", include_plotlyjs="cdn")
    peso_crudo = os.path.getsize("ventas_crudas.html")
    peso_agregada = os.path.getsize("ventas_mensuales.html")
    assert peso_agregada < peso_crudo, (
        f"Agregado pesa {peso_agregada} y crudo {peso_crudo}: agrega antes de dibujar"
    )

    ruta = "informe_practica.html"
    pagina_dos_graficos(crudo, agregada, ruta)
    contenido = Path(ruta).read_text(encoding="utf-8")
    assert contenido.startswith("<html>"), "La página empieza por <html>"
    duplicado = (crudo.to_html(full_html=False, include_plotlyjs=True)
                 + agregada.to_html(full_html=False, include_plotlyjs=True))
    assert len(contenido) < len(duplicado) - 1_000_000, (
        "plotly.js no debe repetirse en la página: que lo incluya solo el primero"
    )
    os.remove(ruta)
    os.remove("ventas_crudas.html")
    os.remove("ventas_mensuales.html")

    print("Práctica superada: las tres funciones dan bien")
