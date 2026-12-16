# Paneles y varios gráficos juntos

`paneles.ipynb`: un panel por categoría con una línea por año, escala común o
propia y, al final, barras y un anillo en el mismo lienzo con `make_subplots`.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout paneles.ipynb > /dev/null
```