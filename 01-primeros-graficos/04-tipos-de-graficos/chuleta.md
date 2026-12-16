# Chuleta: Plotly Express y el diseño de una figura

Las funciones y propiedades vistas hasta la lección de tipos de gráficos, con
los datos de Brújula.

## Dibujar

| Función | Dibuja | Cuándo usarla |
|---|---|---|
| `px.line(df, x=..., y=...)` | Líneas | Una evolución en el tiempo |
| `px.bar(df, x=..., y=...)` | Barras | Comparar categorías; con `orientation="h"` las barras van en horizontal |
| `px.scatter(df, x=..., y=...)` | Puntos | Ver la relación entre dos cifras; con `color=` un color por grupo |
| `px.histogram(df, x=...)` | Histograma | Cómo se reparte un valor; con `marginal="box"` una caja de resumen |
| `px.box(df, x=..., y=...)` | Caja | La dispersión de cada grupo; con `points="all"` cada punto a la vista |
| `px.treemap(df, path=[...], values=...)` | Treemap | Las partes dentro de un todo |

## Orden, color y cifras

| Parámetro | Dónde | Qué hace |
|---|---|---|
| `labels={"columna": "Texto"}` | Al dibujar | Cambia el texto de ejes y leyenda |
| `category_orders={"col": lista}` | Al dibujar | Fija el orden de las categorías en el eje |
| `color_discrete_map={"cat": "#hex"}` | Al dibujar | Asigna un color a cada categoría por su nombre |
| `text_auto=",.0f"` | `px.bar` | Escribe el valor en cada barra con separador de miles |
| `separators=",."` | `update_layout` | Punto para los miles y coma para los decimales |
| `template="plotly_white"` | `update_layout` | Fondo, rejilla y fuentes de toda la figura |
| `title="Conclusión<br><sup>subtítulo</sup>"` | `update_layout` | El título dice la conclusión; `<br><sup>` baja a una línea más pequeña |
| `showlegend=False` | `update_layout` | Quita la leyenda |

## El recuadro al pasar el ratón

| Parámetro | Qué hace |
|---|---|
| `hover_name="producto"` | El título del recuadro es el valor de esa columna |
| `hover_data={"col": ":,.2f"}` | Da formato a una columna; `False` la quita del recuadro |
| `hovermode="x unified"` | Una línea, un recuadro con el valor de todas las trazas |
| `fig.add_annotation(x=..., y=..., text=...)` | Texto fijo sobre un punto, sin depender del ratón |
| `hovertemplate` | Plantilla línea a línea; `%{y:,.2f}` da formato; termina en `<extra></extra>` |

## Leer el mensaje de error

| Error | Significado |
|---|---|
| `titlefont` | La propiedad ya no existe: se escribe `title_font` |
| La tabla es ancha y sale una línea | En `px.line` pasa la lista de columnas en `y` |
