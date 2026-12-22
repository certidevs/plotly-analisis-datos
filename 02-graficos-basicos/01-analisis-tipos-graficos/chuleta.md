# Chuleta: los gráficos básicos de Plotly Express

Las funciones y propiedades vistas en el módulo, con los datos de Brújula.

## Dibujar

| Función | Dibuja | Cuándo usarla |
|---|---|---|
| `px.line(df, x=..., y=...)` | Líneas | Una evolución en el tiempo; con `markers=True` los puntos a la vista |
| `px.bar(df, x=..., y=...)` | Barras | Comparar categorías; con `orientation="h"` las barras van en horizontal |
| `px.scatter(df, x=..., y=...)` | Puntos | Ver la relación entre dos cifras; con `color=` un color por grupo |
| `px.histogram(df, x=...)` | Histograma | Cómo se reparte un valor; con `marginal="box"` una caja de resumen encima |
| `px.box(df, x=..., y=...)` | Caja | La dispersión de cada grupo; con `points="all"` cada punto a la vista |
| `px.violin(df, x=..., y=...)` | Violín | La forma de la distribución; con `box=True` la caja dentro |
| `px.pie(df, names=..., values=...)` | Círculo | Partes de un todo; con `hole=0.4` un anillo |
| `px.treemap(df, path=[...], values=...)` | Treemap | Las partes dentro de un todo, en varios niveles |

## Orden, color y cifras

| Parámetro | Dónde | Qué hace |
|---|---|---|
| `labels={"columna": "Texto"}` | Al dibujar | Cambia el texto de ejes y leyenda |
| `category_orders={"col": lista}` | Al dibujar | Fija el orden de las categorías en el eje |
| `color_discrete_map={"cat": "#hex"}` | Al dibujar | Asigna un color a cada categoría por su nombre |
| `color_discrete_sequence=[...]` | Al dibujar | Cambia la paleta de colores por defecto |
| `text_auto=",.0f"` | `px.bar` | Escribe el valor en cada barra con separador de miles |
| `separators=",."` | `update_layout` | Punto para los miles y coma para los decimales |
| `template="plotly_white"` | `update_layout` | Fondo, rejilla y fuentes de toda la figura |
| `title="Conclusión"` | Al dibujar | El título dice una conclusión, no el tema |
| `showlegend=False` | `update_layout` | Quita la leyenda |
| `facet_col="col"` | Al dibujar | Un panel por valor de la columna, sin declarar la cuadrícula |

## El recuadro al pasar el ratón

| Parámetro | Qué hace |
|---|---|
| `hover_name="producto"` | El título del recuadro es el valor de esa columna |
| `hover_data={"col": ":,.2f"}` | Da formato a una columna; `False` la quita del recuadro |
| `hovermode="x unified"` | Una línea, un recuadro con el valor de todas las trazas |
| `hovertemplate` | Plantilla línea a línea; `%{y:,.2f}` da formato; termina en `<extra></extra>` |
