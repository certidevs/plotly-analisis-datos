# pages/home.py
import dash
from dash import html
import plotly.express as px

dash.register_page(__name__, path="/", title="Inicio")

df = px.data.gapminder().query("year == 2007")
fig = px.scatter(df, x="gdpPercap", y="lifeExp",
                 color="continent", hover_name="country",
                 log_x=True, size="pop", size_max=50,
                 title="Visión global en 2007")

layout = html.Div([
    html.H1("Panel global"),
    html.P("Exploración interactiva de datos de Gapminder."),
    dash.dcc.Graph(figure=fig)
])
