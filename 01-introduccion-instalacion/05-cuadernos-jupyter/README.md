# Integración con Jupyter Notebooks

`cuadernos.ipynb`: los renderizadores de figuras en el cuaderno,
`FigureWidget` para la interacción bidireccional y la configuración global.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout cuadernos.ipynb > /dev/null
```
