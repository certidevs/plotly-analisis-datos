"""Práctica: un layout con tres componentes.

En el módulo 6 el layout es un árbol de componentes Python que Dash convierte
en HTML. Aquí se construye a mano y se comprueba recorriendo el árbol, sin
arrancar ningún servidor.

Rellena el código donde pone `raise NotImplementedError` y ejecuta:

    uv run python 06-dash/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

from dash import dcc, html
from dash.development.base_component import Component


def construir_layout():
    """El layout del panel de ventas.

    Devuelve un `html.Div` que contiene, en este orden, tres componentes:
    - un `html.H1` con el texto "Panel de ventas";
    - un `dcc.Dropdown` con id `filtro-canal`, las opciones App, Tienda y
      Web, el valor inicial "Web" y `clearable=False`;
    - un `dcc.Graph` con id `grafico`.
    """
    raise NotImplementedError("Completa la función construir_layout")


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
