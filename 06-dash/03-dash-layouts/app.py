from dash import Dash, html, dcc
import plotly.express as px

df = px.data.gapminder().query("year == 2007")

app = Dash()

fig1 = px.scatter(df, x="gdpPercap", y="lifeExp",
                  color="continent", log_x=True)
fig2 = px.histogram(df, x="lifeExp", nbins=20, color="continent")

app.layout = html.Div([
    html.H1("Análisis Gapminder 2007"),
    html.Div([
        html.Div([
            dcc.Graph(figure=fig1)
        ], style={"flex": "1", "minWidth": "0"}),
        html.Div([
            dcc.Graph(figure=fig2)
        ], style={"flex": "1", "minWidth": "0"})
    ], style={"display": "flex", "gap": "10px"})
])

if __name__ == "__main__":
    app.run(debug=True)
