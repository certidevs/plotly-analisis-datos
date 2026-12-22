"""Pruebas del esqueleto de aplicación Dash.

No arranca ningún servidor: comprueba el layout y la figura por dentro.

    uv run python piezas/pruebas/test_esqueleto_dash.py
"""

import sys
from pathlib import Path

import plotly.express as px
from dash import dcc, html

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "esqueleto_dash"))

from app import crear_app, figura_filtro  # noqa: E402

datos = px.data.gapminder()


def prueba_figura_filtro():
    fig = figura_filtro(datos, x="gdpPercap", y="lifeExp", color="continent", valor="Europe")
    esperados = int((datos["continent"] == "Europe").sum())
    assert sum(len(traza.x) for traza in fig.data) == esperados, (
        f"Deberían quedar {esperados} países, no {sum(len(t.x) for t in fig.data)}"
    )
    print("prueba_figura_filtro: OK")


def prueba_crear_app():
    app = crear_app(datos, x="gdpPercap", y="lifeExp", color="continent", titulo="Panel")
    assert app.title == "Panel"

    componentes = [app.layout] + list(app.layout.children)
    assert any(isinstance(c, html.H1) for c in componentes), "Falta el título"
    dropdowns = [c for c in componentes if isinstance(c, dcc.Dropdown)]
    assert len(dropdowns) == 1, "Hay un único desplegable"
    assert dropdowns[0].id == "filtro-color"
    assert "Europe" in dropdowns[0].options, "Las opciones son los valores de la columna"
    graficos = [c for c in componentes if isinstance(c, dcc.Graph)]
    assert len(graficos) == 1 and graficos[0].id == "grafico"
    print("prueba_crear_app: OK")


def prueba_el_servidor_responde():
    app = crear_app(datos, x="gdpPercap", y="lifeExp", color="continent")
    cliente = app.server.test_client()
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200, f"El servidor responde {respuesta.status_code}"
    print("prueba_el_servidor_responde: OK")


if __name__ == "__main__":
    prueba_figura_filtro()
    prueba_crear_app()
    prueba_el_servidor_responde()
    print("Todas las pruebas del esqueleto Dash pasan")
