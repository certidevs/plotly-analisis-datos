"""Práctica: una figura con título, ejes con formato y una anotación.

Trabaja con los datos de Brújula que ya has descargado (`datos/ventas.csv`) y
resuelve estas dos funciones con lo visto en las lecciones de layouts y ejes,
y de anotaciones y formas: título, formato de los números y una anotación con
flecha.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 04-personalizacion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Devuelve las ventas tal cual salen del fichero."""
    return pd.read_csv(DATOS / "ventas.csv")


def importe_por_ciudad(ventas: pd.DataFrame) -> pd.DataFrame:
    """Una fila por ciudad, con el importe vendido, de más a menos."""
    return (
        ventas.groupby("ciudad", as_index=False)["importe"]
        .sum()
        .sort_values("importe", ascending=False)
    )


def figura_ciudades(por_ciudad: pd.DataFrame):
    """Barras por ciudad con el diseño completo.

    Debe llevar:
    - un título que diga una conclusión, no el tema;
    - etiquetas en español para los dos ejes;
    - `separators=",."`, para que los importes salgan en formato español;
    - una anotación con flecha (`showarrow=True`) que apunte a la primera barra,
      con un texto que diga qué ciudad es la que más vende.
    """
    raise NotImplementedError("Completa la función figura_ciudades")


if __name__ == "__main__":
    ventas = leer_ventas()
    por_ciudad = importe_por_ciudad(ventas)
    fig = figura_ciudades(por_ciudad)

    assert fig.data[0].type == "bar", "Usa px.bar"
    assert fig.layout.title.text and len(fig.layout.title.text) > 10, (
        "El título debe decir una conclusión"
    )
    assert fig.layout.separators == ",.", "Fija separators=',.'"
    assert fig.layout.xaxis.title.text, "El eje x lleva etiqueta"
    assert fig.layout.yaxis.title.text, "El eje y lleva etiqueta"

    anotaciones = fig.layout.annotations
    assert len(anotaciones) >= 1, "Falta la anotación"
    assert anotaciones[0].showarrow is True, "La anotación lleva flecha"
    assert anotaciones[0].text and len(anotaciones[0].text) > 5, (
        "La anotación dice qué ciudad vende más"
    )

    print("Práctica superada: el diseño completo da bien")
