from dash import Dash, html, dcc
import plotly.express as px

# Instancia de la aplicación
app = Dash()

# Datos de ejemplo
df = px.data.gapminder().query("year == 2007")
fig = px.scatter(df, x="gdpPercap", y="lifeExp",
                 color="continent", hover_name="country",
                 log_x=True, size="pop", size_max=50,
                 title="PIB por habitante y esperanza de vida (2007)")

# Layout: descripción declarativa de la interfaz
app.layout = html.Div([
    html.H1("Mi primer dashboard con Dash"),
    html.P("Exploración de datos de Gapminder."),
    dcc.Graph(figure=fig)
])

# Arranque del servidor
if __name__ == "__main__":
    app.run(debug=True)
