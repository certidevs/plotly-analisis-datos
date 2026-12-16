# Exportar y publicar un gráfico

`exportar.ipynb`: cuánto pesa un HTML según cómo incluya plotly.js, varias
figuras en una página con una sola librería, un PNG para un documento, el peso
de agregar los datos antes de dibujar y una animación por meses.

`chuleta.md`: las opciones de exportación vistas en la lección, en tabla.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout exportar.ipynb > /dev/null
```