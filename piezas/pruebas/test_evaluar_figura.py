"""Pruebas del evaluador de figuras.

    uv run python piezas/pruebas/test_evaluar_figura.py
"""

import sys
import tempfile
from pathlib import Path

import plotly.express as px
import plotly.graph_objects as go

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from evaluar_figura import (  # noqa: E402
    escribir_informe,
    informe_markdown,
    revisar_figura,
)


def figura_completa():
    df = px.data.iris()
    return px.scatter(
        df, x="sepal_width", y="sepal_length", color="species",
        title="Los sépalos miden poco más de tres centímetros",
        labels={"sepal_width": "Ancho del sépalo (cm)", "sepal_length": "Longitud (cm)"},
        width=700, height=450,
    )


def prueba_figura_aprobada():
    resultado = revisar_figura(figura_completa(), "iris")
    assert resultado.aprobada, f"No debería tener problemas: {resultado.problemas}"
    assert not resultado.avisos, f"No debería tener avisos: {resultado.avisos}"
    print("prueba_figura_aprobada: OK")


def prueba_figura_sin_titulo():
    df = px.data.iris()
    fig = px.scatter(df, x="sepal_width", y="sepal_length")
    resultado = revisar_figura(fig, "sin-titulo")
    assert not resultado.aprobada, "Sin título no se aprueba"
    assert any("título" in p for p in resultado.problemas), resultado.problemas
    print("prueba_figura_sin_titulo: OK")


def prueba_figura_vacia():
    fig = go.Figure()
    resultado = revisar_figura(fig, "vacia")
    assert not resultado.aprobada
    assert any("traza" in p for p in resultado.problemas), resultado.problemas

    fig2 = go.Figure(go.Scatter(x=[], y=[]))
    fig2.update_layout(title="Título de prueba", width=600, height=400)
    resultado2 = revisar_figura(fig2, "vacia2")
    assert any("vacía" in p for p in resultado2.problemas), resultado2.problemas
    print("prueba_figura_vacia: OK")


def prueba_leyenda_apagada_con_varias_trazas():
    df = px.data.iris()
    fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species",
                     title="Título de prueba", width=600, height=400)
    fig.update_layout(showlegend=False)
    resultado = revisar_figura(fig, "sin-leyenda")
    assert resultado.aprobada, "La leyenda apagada es un aviso, no un problema"
    assert any("leyenda" in a for a in resultado.avisos), resultado.avisos
    print("prueba_leyenda_apagada_con_varias_trazas: OK")


def prueba_informe():
    resultado = revisar_figura(figura_completa(), "iris")
    texto = informe_markdown(resultado)
    assert "Informe de la figura: iris" in texto
    assert "aprobada" in texto
    with tempfile.TemporaryDirectory() as temporal:
        ruta = escribir_informe(resultado, Path(temporal) / "informe.md")
        assert ruta.exists(), "El informe no se ha escrito"
        assert "Informe de la figura" in ruta.read_text(encoding="utf-8")
    print("prueba_informe: OK")


if __name__ == "__main__":
    prueba_figura_aprobada()
    prueba_figura_sin_titulo()
    prueba_figura_vacia()
    prueba_leyenda_apagada_con_varias_trazas()
    prueba_informe()
    print("Todas las pruebas del evaluador de figuras pasan")
