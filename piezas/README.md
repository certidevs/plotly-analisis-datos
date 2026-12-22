# Piezas para llevarse a un proyecto propio

Tres piezas que las lecciones no dan, cada una con sus pruebas. No forman
parte de ninguna lección: son material de trabajo para cuando montes tu
propio proyecto.

| Pieza | Qué es | Pruebas |
|---|---|---|
| [`descargar_datos.py`](descargar_datos.py) | Un cliente de descarga con reintentos, espera creciente y registro | [`pruebas/test_descargar_datos.py`](pruebas/test_descargar_datos.py) |
| [`evaluar_figura.py`](evaluar_figura.py) | Un evaluador que revisa una figura antes de publicarla y escribe su informe en markdown | [`pruebas/test_evaluar_figura.py`](pruebas/test_evaluar_figura.py) |
| [`esqueleto_dash/`](esqueleto_dash/) | Un esqueleto de aplicación Dash con datos, layout y callback en su sitio | [`pruebas/test_esqueleto_dash.py`](pruebas/test_esqueleto_dash.py) |

Las pruebas se ejecutan desde la carpeta del repositorio, sin red ni
servidores:

```bash
uv run python piezas/pruebas/test_descargar_datos.py
uv run python piezas/pruebas/test_evaluar_figura.py
uv run python piezas/pruebas/test_esqueleto_dash.py
```
