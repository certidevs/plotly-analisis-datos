# Módulo 2. Informes interactivos

Paneles con una línea por categoría, menús y botones de periodo sobre un
gráfico, ventas situadas en un mapa y las formas de exportar y publicar una
figura sin que pese de más.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Paneles y varios gráficos juntos | [`01-paneles`](01-paneles/) | `paneles.ipynb` |
| Selectores y periodos | [`02-selectores`](02-selectores/) | `selectores.ipynb` |
| Ventas en un mapa | [`03-mapas`](03-mapas/) | `mapa_ventas.ipynb` |
| Exportar y publicar un gráfico | [`04-exportar-y-publicar`](04-exportar-y-publicar/) | `exportar.ipynb` y `chuleta.md` |

Además de las lecciones hay otra carpeta
[`practicas/`](practicas/) con tres prácticas nuevas y sus soluciones en
`practicas/soluciones/`.

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
uv run python datos/descargar.py
```

Los cuadernos se leen y se ejecutan de arriba abajo. La explicación de cada
paso está en la lección del curso.