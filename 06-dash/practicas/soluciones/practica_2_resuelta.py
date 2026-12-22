"""Solución de la práctica 2: un layout con tres componentes.

Ejecuta la misma comprobación que practica_2.py, con las dos funciones hechas.

    uv run python 06-dash/practicas/soluciones/practica_2_resuelta.py
"""

from dash import dcc, html
from dash.development.base_component import Component


def construir_layout():
    return html.Div([
        html.H1("Panel de ventas"),
        dcc.Dropdown(
            id="filtro-canal",
            options=["App", "Tienda", "Web"],
            value="Web",
            clearable=False,
        ),
        dcc.Graph(id="grafico"),
    ])


def recorrer(componente):
    """Devuelve el componente y todos los suyos, en orden."""
    yield componente
    hijos = getattr(componente, "children", None)
    if hijos is None:
        return
    if not isinstance(hijos, (list, tuple)):
        hijos = [hijos]
    for hijo in hijos:
        if isinstance(hijo, Component):
            yield from recorrer(hijo)


if __name__ == "__main__":
    layout = construir_layout()

    assert isinstance(layout, html.Div), "La raíz del layout es un html.Div"
    componentes = list(recorrer(layout))

    titulos = [c for c in componentes if isinstance(c, html.H1)]
    assert len(titulos) == 1 and titulos[0].children == "Panel de ventas", (
        "Falta el título Panel de ventas"
    )

    dropdowns = [c for c in componentes if isinstance(c, dcc.Dropdown)]
    assert len(dropdowns) == 1, "Hay un único desplegable"
    desplegable = dropdowns[0]
    assert desplegable.id == "filtro-canal", f"El id del desplegable: {desplegable.id}"
    assert desplegable.clearable is False, "El desplegable no se puede dejar vacío"
    assert desplegable.value == "Web", f"El valor inicial es Web: {desplegable.value}"
    opciones = desplegable.options
    valores = {o["value"] if isinstance(o, dict) else o for o in opciones}
    assert valores == {"App", "Tienda", "Web"}, f"Las opciones son {valores}"

    graficos = [c for c in componentes if isinstance(c, dcc.Graph)]
    assert len(graficos) == 1 and graficos[0].id == "grafico", (
        "Hay un único gráfico con id grafico"
    )

    print("Práctica superada: el layout da bien")
