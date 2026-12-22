"""Práctica: el cuerpo de un callback, sin servidor.

En el módulo 6 los callbacks son funciones de Python que reciben el valor de
un componente y devuelven lo que debe cambiar. Aquí se comprueban esas
funciones directamente, sin arrancar ningún servidor, con los datos de
ejemplo de Gapminder que trae Plotly.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 06-dash/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import plotly.express as px

df = px.data.gapminder()


def opciones_anios(df) -> list:
    """Las opciones del desplegable de años, de más antiguo a más reciente.

    Devuelve una lista de diccionarios con `label` y `value`: el año como
    texto en `label` y el año como número en `value`, en orden creciente.
    """
    raise NotImplementedError("Completa la función opciones_anios")


def figura_del_anio(df, anio: int):
    """El gráfico de un año, como lo devolvería un callback.

    Usa `px.scatter` con los puntos de ese año: `x="gdpPercap"`,
    `y="lifeExp"`, `color="continent"`, `hover_name="country"` y
    `log_x=True`. El título debe llevar el año dentro, por ejemplo
    `Indicadores globales (2007)`.
    """
    raise NotImplementedError("Completa la función figura_del_anio")


if __name__ == "__main__":
    opciones = opciones_anios(df)
    anios = sorted(df["year"].unique())
    assert len(opciones) == len(anios), (
        f"Hay {len(anios)} años, así que {len(anios)} opciones: {len(opciones)}"
    )
    assert opciones[0] == {"label": str(anios[0]), "value": anios[0]}, (
        f"La primera opción debe ser el año más antiguo: {opciones[0]}"
    )
    assert opciones[-1]["value"] == anios[-1], "La última opción es el año más reciente"
    assert all(isinstance(o["value"], int) for o in opciones), (
        "El value de cada opción es el año como número"
    )

    for anio in (int(anios[0]), 2007):
        fig = figura_del_anio(df, anio)
        assert str(anio) in fig.layout.title.text, (
            f"El título debe llevar el año {anio}: {fig.layout.title.text}"
        )
        assert fig.layout.xaxis.type == "log", "El eje x va en escala logarítmica"
        puntos = int(df[df["year"] == anio].shape[0])
        assert sum(len(t.x) for t in fig.data) == puntos, (
            f"El gráfico de {anio} lleva {puntos} países"
        )

    print("Práctica superada: el cuerpo del callback da bien")
