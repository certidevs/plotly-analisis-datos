# Ventas en un mapa

`mapa_ventas.ipynb`: las ventas de las diez ciudades situadas con su latitud y
longitud en `mapa.html`, el importe repartido entre los clientes de cada ciudad
y unas barras ordenadas para comparar.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout mapa_ventas.ipynb > /dev/null
```