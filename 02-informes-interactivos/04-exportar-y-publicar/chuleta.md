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
| Los demás llevan `include_plotlyjs=False` | Si no, la librería se repite y la página pesa el doble |
| El gráfico con la librería va antes en la página | Los demás usan la que ya cargó |

## Varios gráficos en un lienzo

| Pieza | Qué hace |
|---|---|
| `make_subplots(rows=1, cols=2)` | Una cuadrícula de celdas |
| `specs=[[{"type": "xy"}, {"type": "domain"}]]` | Declara el tipo de cada celda: ejes o sin ellos |
| `column_widths=[0.6, 0.4]` | El ancho relativo de cada columna |
| `doble.add_trace(barras, row=1, col=1)` | Añade una traza a una celda |
| `go.Pie(...).update(hole=0.4)` | Un anillo en lugar de una tarta llena |

## Selectores sobre un gráfico

| Pieza | Dónde se escribe | Qué hace |
|---|---|---|
| `updatemenus=[dict(type="dropdown", buttons=[...])]` | `update_layout` | Menú desplegable; cada botón cambia `visible` y el título |
| `rangeselector=dict(buttons=[dict(count=1, step="year", stepmode="backward")])` | `update_xaxes` | Botones de periodo sobre el eje de fechas |
| `rangeslider_visible=True` | `update_xaxes` | Barra inferior con la vista general |
| `count` debe ser un número | Rangeselector | Un texto como `"uno"` hace fallar la llamada |

## Medir el peso

| Orden | Qué mide |
|---|---|
| `os.path.getsize("fichero.html")` | Bytes del fichero |
| `len(pagina.encode())` | Bytes de una página escrita a mano |
