# Módulo 1. Introducción e instalación

Qué es Plotly, cómo se instala en un entorno con uv y tu primer gráfico
interactivo con los datos de Brújula.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Introducción a Plotly | [`01-introduccion`](01-introduccion/) | `introduccion.ipynb` |
| Plotly frente a Matplotlib y Seaborn | [`02-comparativa-matplotlib-seaborn`](02-comparativa-matplotlib-seaborn/) | `comparativa.ipynb` |
| Instalación de Plotly | [`03-instalacion`](03-instalacion/) | `comprobacion.ipynb` |
| Primer gráfico interactivo con Plotly | [`04-primer-grafico`](04-primer-grafico/) | `ventas_diarias.ipynb` |
| Integración con Jupyter Notebooks | [`05-cuadernos-jupyter`](05-cuadernos-jupyter/) | `cuadernos.ipynb` |

Además de las lecciones hay una carpeta [`practicas/`](practicas/) con
prácticas nuevas y sus soluciones en `practicas/soluciones/`.

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Los cuadernos se leen y se ejecutan de arriba abajo. La explicación de cada
paso está en la lección del curso.
