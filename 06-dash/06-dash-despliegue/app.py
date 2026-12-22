# app.py
from dash import Dash, html, dcc
import plotly.express as px

app = Dash(__name__)
server = app.server  # Objeto Flask para Gunicorn

df = px.data.gapminder()

app.layout = html.Div([
    html.H1("Mi panel"),
    dcc.Graph(figure=px.scatter(
        df.query("year == 2007"),
        x="gdpPercap", y="lifeExp",
        color="continent", log_x=True,
        hover_name="country"
    ))
])

if __name__ == "__main__":
    app.run(debug=False)
