# pages/not_found_404.py
import dash
from dash import dcc, html

dash.register_page(__name__)

layout = html.Div([
    html.H2("Página no encontrada"),
    html.P("La URL solicitada no existe en esta aplicación."),
    dcc.Link("Volver al inicio", href="/")
], style={"textAlign": "center", "paddingTop": "50px"})
