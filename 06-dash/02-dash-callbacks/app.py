from dash import Dash, dcc, html, Input, Output, callback
import plotly.express as px

df = px.data.gapminder()

app = Dash()

app.layout = html.Div([
    dcc.Dropdown(
        id="dropdown-anio",
        options=[{"label": str(y), "value": y} for y in df["year"].unique()],
        value=2007,
        clearable=False
    ),
    dcc.Graph(id="grafico-mundo")
])

@callback(
    Output("grafico-mundo", "figure"),
    Input("dropdown-anio", "value")
)
def actualizar_grafico(anio):
    subset = df[df["year"] == anio]
    fig = px.scatter(subset,
                     x="gdpPercap", y="lifeExp",
                     size="pop", color="continent",
                     hover_name="country", log_x=True,
                     size_max=50,
                     title=f"Indicadores globales ({anio})")
    return fig

if __name__ == "__main__":
    app.run(debug=True)
