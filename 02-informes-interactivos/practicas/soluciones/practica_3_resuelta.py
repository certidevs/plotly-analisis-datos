"""Solución de la práctica 3: publicar sin peso de más.

Ejecuta la misma comprobación que practica_3.py, con las tres funciones hechas.

    uv run python 02-informes-interactivos/practicas/soluciones/practica_3_resuelta.py
"""

import os
import sys
from pathlib import Path

# La práctica y la solución comparten la lectura del fichero y su carpeta de datos.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402
import plotly.express as px  # noqa: E402

from practica_3 import leer_ventas  # noqa: E402


def figura_cruda(ventas: pd.DataFrame):
    return px.scatter(ventas, x="fecha", y="importe", color="ciudad")


def figura_agregada(ventas: pd.DataFrame):
    ventas = ventas.copy()
    ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()
    por_mes = ventas.groupby(["ciudad", "mes"], as_index=False)["importe"].sum()
    return px.line(por_mes, x="mes", y="importe", color="ciudad",
                   labels={"mes": "Mes", "importe": "Ventas (€)", "ciudad": "Ciudad"})


def pagina_dos_graficos(fig_uno, fig_dos, ruta: str) -> None:
    partes = [fig_uno.to_html(full_html=False, include_plotlyjs=True),
              fig_dos.to_html(full_html=False, include_plotlyjs=False)]
    pagina = "<html><body>" + "".join(partes) + "</body></html>"
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(pagina)


if __name__ == "__main__":
    ventas = leer_ventas()

    crudo = figura_cruda(ventas)
    agregada = figura_agregada(ventas)
    assert sum(len(traza.x) for traza in crudo.data) == len(ventas)
    assert len(agregada.data) == 10

    crudo.write_html("ventas_crudas.html", include_plotlyjs="cdn")
    agregada.write_html("ventas_mensuales.html", include_plotlyjs="cdn")
    peso_crudo = os.path.getsize("ventas_crudas.html")
    peso_agregada = os.path.getsize("ventas_mensuales.html")
    assert peso_agregada < peso_crudo

    ruta = "informe_practica.html"
    pagina_dos_graficos(crudo, agregada, ruta)
    contenido = Path(ruta).read_text(encoding="utf-8")
    assert contenido.startswith("<html>")
    duplicado = (crudo.to_html(full_html=False, include_plotlyjs=True)
                 + agregada.to_html(full_html=False, include_plotlyjs=True))
    assert len(contenido) < len(duplicado) - 1_000_000
    os.remove(ruta)
    os.remove("ventas_crudas.html")
    os.remove("ventas_mensuales.html")

    print("Práctica superada: las tres funciones dan bien")