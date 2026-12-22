# Chuleta: personalización de una figura

Las propiedades vistas en el módulo, con los datos de Brújula.

## Diseño de la figura

| Propiedad | Dónde | Qué hace |
|---|---|---|
| `title="Conclusión"` / `title_font=dict(size=18)` | `update_layout` | El título y su letra; `titlefont` ya no existe |
| `separators=",."` | `update_layout` | Punto para los miles y coma para los decimales |
| `template="plotly_white"` | `update_layout` | Fondo, rejilla y fuentes de toda la figura |
| `plot_bgcolor` / `paper_bgcolor` | `update_layout` | El color del área de trazas y del fondo de la figura |
| `font=dict(family=..., size=...)` | `update_layout` | La letra de toda la figura |
| `width` / `height` | `update_layout` | El tamaño de la figura en píxeles |
| `margin={"l": 40, "r": 40, "t": 60, "b": 40}` | `update_layout` | Los márgenes alrededor del área de trazas |

## Ejes

| Propiedad | Dónde | Qué hace |
|---|---|---|
| `xaxis_title` / `yaxis_title` | `update_layout` | El texto de cada eje; también con `update_xaxes(title=...)` |
| `tickformat=",d"` | `update_xaxes` / `update_yaxes` | Da formato a las marcas: `,.0f` para importes, `%d/%m` para fechas |
| `range=[min, max]` | `update_xaxes` / `update_yaxes` | Fija el rango visible del eje |
| `type="log"` | `update_xaxes` / `update_yaxes` | Escala logarítmica en ese eje |
| `categoryorder="total descending"` | `update_xaxes` | Ordena las categorías por su total, de mayor a menor |

## Anotaciones, líneas y formas

| Pieza | Qué hace |
|---|---|
| `fig.add_annotation(x=..., y=..., text=..., showarrow=True)` | Texto sobre un punto, con o sin flecha |
| `xref="paper", yref="paper"` | Coordenadas relativas al área del gráfico, de 0 a 1, para fijar texto en una esquina |
| `fig.add_hline(y=..., annotation_text=...)` | Una línea horizontal con su etiqueta |
| `fig.add_vline(x=..., annotation_text=...)` | Una línea vertical con su etiqueta |
| `fig.add_shape(type="rect", x0=..., x1=..., y0=..., y1=...)` | Un rectángulo dibujado sobre las trazas |
| `fig.add_hrect(y0=..., y1=...)` / `fig.add_vrect(x0=..., x1=...)` | Una banda rectangular que destaca un rango de valores |

## Colores

| Parámetro | Dónde | Qué hace |
|---|---|---|
| `color_discrete_sequence=[...]` | Al dibujar | La paleta para las categorías |
| `color_discrete_map={"cat": "#hex"}` | Al dibujar | Un color por categoría, por su nombre |
| `color_continuous_scale="Plasma"` | Al dibujar | La escala para una variable numérica; también una lista de tuplas `(fracción, color)` |
| `marker=dict(color=..., size=...)` | `update_traces` | El color y el tamaño de los puntos o barras |

## Cuadrículas y facetas

| Pieza | Dónde | Qué hace |
|---|---|---|
| `make_subplots(rows=..., cols=...)` | graph_objects | La cuadrícula explícita, celda por celda |
| `shared_xaxes=True` / `shared_yaxes=True` | `make_subplots` | Ejes compartidos entre paneles |
| `specs=[[{"type": "xy"}, {"type": "domain"}]]` | `make_subplots` | El tipo de cada celda: con ejes o sin ellos, para mezclar barras y anillos |
| `column_widths=[0.6, 0.4]` | `make_subplots` | El ancho relativo de cada columna |
| `fig.add_trace(traza, row=1, col=2)` | graph_objects | Añade una traza a una celda; la numeración empieza en 1 |
| `facet_col="col"` | Express | Un panel por valor de la columna, sin declarar la cuadrícula |

## Temas propios

| Pieza | Qué hace |
|---|---|
| `px.colors.sequential`, `.qualitative`, `.diverging`, `.cyclic` | Las familias de colores de Plotly |
| `go.layout.Template(...)` | Un tema propio: colores, fuentes y diseño |
| `pio.templates["mi_tema"] = tema` | Registra el tema para usarlo con `template="mi_tema"` |
| `pio.templates.default = "plantilla"` | El tema por defecto de todos los gráficos posteriores |
| `pio.templates.default = "a+b"` | Combina dos plantillas, la última manda |
