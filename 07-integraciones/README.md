# Módulo 7. Integraciones

Pandas como fuente de datos, las dos APIs juntas, exportación a HTML, imagen
y PDF, y gráficos dentro de una aplicación Streamlit.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Integración con Pandas: DataFrames en Plotly Express | [`01-pandas`](01-pandas/) | `pandas_plotly.ipynb` |
| Plotly Express y Graph Objects: alto nivel y bajo nivel | [`02-express-graph-objects`](02-express-graph-objects/) | `express_graph_objects.ipynb` |
| Exportar y publicar: HTML, PNG, SVG y PDF | [`03-exportacion`](03-exportacion/) | `exportacion.ipynb` |
| Integración con Streamlit: st.plotly_chart | [`04-streamlit`](04-streamlit/) | `app.py` |

Además de las lecciones hay una carpeta [`practicas/`](practicas/) con
prácticas nuevas y sus soluciones en `practicas/soluciones/`.

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Los cuadernos se leen y se ejecutan de arriba abajo. La explicación de cada
paso está en la lección del curso.
