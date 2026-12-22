# pages/analisis.py
import dash
from dash import html, dcc, Input, Output, callback
import plotly.express as px

dash.register_page(__name__, path="/analisis", title="Análisis")

df = px.data.gapminder()

layout = html.Div([
    html.H2("Análisis por continente"),
    dcc.Dropdown(
        id="analisis-continente",
        options=sorted(df["continent"].unique().tolist()),
        value="Europe", clearable=False
    ),
    dcc.Graph(id="analisis-grafico")
])

@callback(
    Output("analisis-grafico", "figure"),
    Input("analisis-continente", "value")
)
def actualizar_analisis(continente):
    subset = df[df["continent"] == continente]
    return px.line(
        subset.groupby("year")["lifeExp"].mean().reset_index(),
        x="year", y="lifeExp",
        title=f"Esperanza de vida en {continente}"
    )
