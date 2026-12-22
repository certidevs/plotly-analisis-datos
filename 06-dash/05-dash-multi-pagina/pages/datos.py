# pages/datos.py
import dash
from dash import html, dash_table
import plotly.express as px

dash.register_page(__name__, path="/datos", title="Datos")

df = px.data.gapminder().query("year == 2007").sort_values("lifeExp", ascending=False)

layout = html.Div([
    html.H2("Tabla de datos"),
    dash_table.DataTable(
        data=df[["country", "continent", "lifeExp", "gdpPercap"]].to_dict("records"),
        columns=[
            {"name": "País", "id": "country"},
            {"name": "Continente", "id": "continent"},
            {"name": "Esp. de vida", "id": "lifeExp"},
            {"name": "PIB per cápita", "id": "gdpPercap"}
        ],
        sort_action="native",
        filter_action="native",
        page_size=15
    )
])
