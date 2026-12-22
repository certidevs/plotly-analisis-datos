# app.py
import os
import dash
from dash import Dash, dcc, html, page_container

app = Dash(__name__, use_pages=True)

app.layout = html.Div([
    html.Nav([
        dcc.Link(
            page["title"], href=page["relative_path"],
            style={"marginRight": "20px", "color": "white"}
        )
        for page in dash.page_registry.values()
        if page["module"] != "pages.not_found_404"
    ], style={"backgroundColor": "#2c3e50", "padding": "12px 24px"}),
    html.Main([page_container], style={"padding": "24px"})
])

if __name__ == "__main__":
    app.run(debug=False, port=int(os.environ.get("PORT", "8050")))
