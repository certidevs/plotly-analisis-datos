# Qué se lee al pasar el ratón

`informacion_emergente.ipynb`: un punto por producto con el nombre y el formato
en el recuadro emergente, el producto más vendido anotado sobre su punto y las
líneas de los canales comparadas en un solo recuadro.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout informacion_emergente.ipynb > /dev/null
```