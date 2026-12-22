"""Solución de la práctica 1: el cuerpo de un callback, sin servidor.

Ejecuta la misma comprobación que practica_1.py, con las dos funciones hechas.

    uv run python 06-dash/practicas/soluciones/practica_1_resuelta.py
"""

import plotly.express as px

df = px.data.gapminder()


def opciones_anios(df) -> list:
    anios = sorted(df["year"].unique())
    return [{"label": str(a), "value": int(a)} for a in anios]


def figura_del_anio(df, anio: int):
    subset = df[df["year"] == anio]
    return px.scatter(
        subset,
        x="gdpPercap",
        y="lifeExp",
        color="continent",
        hover_name="country",
        log_x=True,
        title=f"Indicadores globales ({anio})",
    )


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
