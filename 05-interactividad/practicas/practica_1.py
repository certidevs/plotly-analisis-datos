"""Práctica: el recuadro al pasar el ratón y el dato principal.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto hasta la lección de hover info:
`hover_name`, `hover_data`, `labels` y anotaciones.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 05-interactividad/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def resumen_productos(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por producto, con su categoría, sus unidades y su importe.

    Usa `groupby` con `agg` para calcular varias cifras por grupo a la vez.
    """
    raise NotImplementedError("Completa la función resumen_productos")


def figura_productos(resumen: pd.DataFrame):
    """Un punto por producto con `px.scatter`: unidades en x e importe en y.

    Debe llevar:
    - `hover_name="producto"`, para que el recuadro se titule con el producto;
    - `hover_data` con las unidades con separador de miles (`":,"`) y el
      importe con dos decimales (`":,.2f"`);
    - etiquetas en español para los dos ejes;
    - una anotación fija sobre el producto con más importe, con el texto
      `"Más vendido: <nombre del producto>"`.
    """
    raise NotImplementedError("Completa la función figura_productos")


if __name__ == "__main__":
    ventas = leer_ventas()
    resumen = resumen_productos(ventas)
    assert len(resumen) == ventas["producto"].nunique(), (
        f"Hay {ventas['producto'].nunique()} productos, no {len(resumen)}"
    )
    assert round(resumen["importe"].sum(), 2) == round(ventas["importe"].sum(), 2), (
        "El resumen no suma el total de ventas"
    )
    assert {"categoria", "producto", "unidades", "importe"} <= set(resumen.columns), (
        "Faltan columnas en el resumen"
    )

    fig = figura_productos(resumen)
    assert all(traza.hovertext is not None for traza in fig.data), (
        "Usa hover_name='producto'"
    )
    assert sum(len(traza.hovertext) for traza in fig.data) == len(resumen), (
        "Un nombre por punto"
    )
    assert len(fig.layout.annotations) == 1, "Debe haber una anotación fija"
    assert "Más vendido" in fig.layout.annotations[0].text, (
        'El texto de la anotación empieza por "Más vendido"'
    )
    assert fig.layout.xaxis.title.text == "Unidades vendidas", "Etiqueta el eje x"
    assert fig.layout.yaxis.title.text == "Ventas (€)", "Etiqueta el eje y"

    print("Práctica superada: las dos funciones dan bien")
