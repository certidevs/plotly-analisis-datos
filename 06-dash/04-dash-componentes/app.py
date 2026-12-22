from dash import Dash, html, dcc, Input, Output, callback
import plotly.express as px

df = px.data.gapminder()

app = Dash()

app.layout = html.Div([
    html.Label("Selecciona un continente:"),
    dcc.Dropdown(
        id="dropdown-continente",
        options=[{"label": c, "value": c}
                 for c in sorted(df["continent"].unique())],
        value="Europe",
        clearable=False
    ),
    dcc.Graph(id="grafico-continente")
])

@callback(
    Output("grafico-continente", "figure"),
    Input("dropdown-continente", "value")
)
def actualizar(continente):
    subset = df[df["continent"] == continente]
    return px.line(subset.groupby("year")["lifeExp"].mean().reset_index(),
                   x="year", y="lifeExp",
                   title=f"Esperanza de vida media en {continente}")

if __name__ == "__main__":
    app.run(debug=True)
