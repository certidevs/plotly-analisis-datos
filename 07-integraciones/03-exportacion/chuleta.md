# Chuleta: exportar y publicar

Las opciones vistas en la lección de exportar y publicar, con los datos de
Brújula.

## Guardar una figura

| Orden o parámetro | Qué hace | Peso aproximado |
|---|---|---|
| `fig.write_html("grafico.html")` | HTML con plotly.js dentro | Unos 4,8 MB |
| `fig.write_html(..., include_plotlyjs="cdn")` | HTML que pide plotly.js a internet | Unas 21 KB, necesita conexión |
| `fig.write_html(..., include_plotlyjs="directory")` | HTML pequeño más `plotly.min.js` en la misma carpeta | Unas 21 KB más la librería |
| `fig.write_image("grafico.png", width=900, height=500)` | PNG para un documento, con Kaleido | Unas decenas de KB, necesita Chrome |
| `fig.to_html(full_html=False, include_plotlyjs=False)` | Solo la parte del gráfico, para una página | Sin la librería |

## Varias figuras en una página

| Regla | Motivo |
|---|---|
| El primer gráfico lleva `include_plotlyjs=True` | La librería se carga una sola vez |
| Los demás llevan `include_plotlyjs=False` | Si no, la librería se repite en cada gráfico y la página pesa mucho más |
| El gráfico con la librería va antes en la página | Los demás usan la que ya cargó |

## Resolución y formato de imagen

| Parámetro | Qué hace |
|---|---|
| `width` / `height` | El tamaño de la imagen en píxeles |
| `scale=2` | Duplica los píxeles: la imagen sale más nítida, con el mismo aspecto |
| `format="svg"` / `"pdf"` / `"jpeg"` | El formato de salida de `write_image` y `to_image` |
| `fig.to_image(format="png")` | Devuelve los bytes de la imagen, para incrustarlos donde haga falta |

## Medir el peso

| Orden | Qué mide |
|---|---|
| `os.path.getsize("fichero.html")` | Bytes del fichero |
| `len(pagina.encode())` | Bytes de una página escrita a mano |
