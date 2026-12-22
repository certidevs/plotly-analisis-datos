"""Esqueleto de aplicación Dash, listo para llevarse a un proyecto propio.

La pieza deja claro dónde va cada cosa: los datos, el layout y el callback.
Cambia `datos` por los tuyos y ajusta las columnas de `crear_app`. Se
ejecuta con `python app.py` y abre `http://127.0.0.1:8050/`.

Las pruebas están en `piezas/pruebas/test_esqueleto_dash.py`.
"""

import plotly.express as px
from dash import Dash, Input, Output, dcc, html


def figura_filtro(datos, x: str, y: str, color: str, valor):
    """La figura del filtro: los puntos de un valor de la columna de color."""
    subset = datos[datos[color] == valor]
    return px.scatter(subset, x=x, y=y, color=color, title=f"{y} por {x}")


def crear_app(datos, x: str, y: str, color: str, titulo: str = "Panel") -> Dash:
    """Monta la aplicación completa con sus datos, layout y callback."""
    app = Dash(__name__)
    app.title = titulo

    opciones = sorted(datos[color].unique().tolist())

    app.layout = html.Div([
        html.H1(titulo),
        dcc.Dropdown(
            id="filtro-color",
            options=opciones,
            value=opciones[0],
            clearable=False,
        ),
        dcc.Graph(id="grafico"),
    ])

    @app.callback(
        Output("grafico", "figure"),
        Input("filtro-color", "value"),
    )
    def actualizar(valor):
        return figura_filtro(datos, x, y, color, valor)

    return app


if __name__ == "__main__":
    # Cambia estos datos por los del proyecto: un DataFrame y sus columnas.
    datos = px.data.gapminder()
    app = crear_app(datos, x="gdpPercap", y="lifeExp", color="continent",
                    titulo="Panel de Gapminder")
    app.run(debug=True)
