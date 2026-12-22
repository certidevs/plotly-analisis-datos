# plotly-analisis-datos

Código, datos y prácticas del curso **Plotly** de [CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los cuadernos y las aplicaciones de cada lección, ejecutables de principio a fin con los datos de Brújula, más prácticas, chuletas y piezas para llevarse a un proyecto propio. **No sustituye al curso**: las explicaciones, las capturas y los retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/) con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code y elige el entorno del proyecto en tus cuadernos (*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque son grandes y siempre salen iguales.

Ningún ejemplo llama a modelos ni a servicios de pago: todo se ejecuta en tu ordenador, sin claves ni saldo.

## Qué hay dentro

| Módulo | Lección | Carpeta |
|---|---|---|
| 1. Introducción e instalación | Introducción a Plotly | [`01-introduccion/`](01-introduccion-instalacion/01-introduccion/) |
| 1. Introducción e instalación | Plotly frente a Matplotlib y Seaborn | [`02-comparativa-matplotlib-seaborn/`](01-introduccion-instalacion/02-comparativa-matplotlib-seaborn/) |
| 1. Introducción e instalación | Instalación de Plotly | [`03-instalacion/`](01-introduccion-instalacion/03-instalacion/) |
| 1. Introducción e instalación | Primer gráfico interactivo con Plotly | [`04-primer-grafico/`](01-introduccion-instalacion/04-primer-grafico/) |
| 1. Introducción e instalación | Integración con Jupyter Notebooks | [`05-cuadernos-jupyter/`](01-introduccion-instalacion/05-cuadernos-jupyter/) |
| 2. Gráficos básicos | Barras, distribuciones y jerarquías | [`01-analisis-tipos-graficos/`](02-graficos-basicos/01-analisis-tipos-graficos/) |
| 2. Gráficos básicos | Gráficos de dispersión (scatter) | [`02-scatter/`](02-graficos-basicos/02-scatter/) |
| 2. Gráficos básicos | Gráficos de líneas | [`03-line/`](02-graficos-basicos/03-line/) |
| 2. Gráficos básicos | Gráficos de barras | [`04-bar/`](02-graficos-basicos/04-bar/) |
| 2. Gráficos básicos | Gráficos circulares y de anillo | [`05-pie/`](02-graficos-basicos/05-pie/) |
| 2. Gráficos básicos | Histogramas | [`06-histogramas/`](02-graficos-basicos/06-histogramas/) |
| 2. Gráficos básicos | Diagramas de caja y de violín | [`07-box-violin/`](02-graficos-basicos/07-box-violin/) |
| 3. Gráficos avanzados | Mapas de calor | [`01-heatmaps/`](03-graficos-avanzados/01-heatmaps/) |
| 3. Gráficos avanzados | Mapas geográficos: choropleth y puntos con px.scatter_map | [`02-mapas/`](03-graficos-avanzados/02-mapas/) |
| 3. Gráficos avanzados | Gráficos jerárquicos: sunburst y treemap | [`03-sunburst-treemap/`](03-graficos-avanzados/03-sunburst-treemap/) |
| 3. Gráficos avanzados | Gráficos de embudo | [`04-funnel/`](03-graficos-avanzados/04-funnel/) |
| 3. Gráficos avanzados | Gráficos 3D | [`05-graficos-3d/`](03-graficos-avanzados/05-graficos-3d/) |
| 4. Personalización | Layouts y ejes: título, formato y orden de categorías | [`01-layouts-ejes/`](04-personalizacion/01-layouts-ejes/) |
| 4. Personalización | Anotaciones y formas | [`02-anotaciones/`](04-personalizacion/02-anotaciones/) |
| 4. Personalización | Colores y escalas | [`03-colores/`](04-personalizacion/03-colores/) |
| 4. Personalización | Temas y plantillas | [`04-temas-templates/`](04-personalizacion/04-temas-templates/) |
| 4. Personalización | Subplots y paneles: facetas y cuadrículas | [`05-subplots/`](04-personalizacion/05-subplots/) |
| 5. Interactividad | Hover info: qué se lee al pasar el ratón | [`01-hover-info/`](05-interactividad/01-hover-info/) |
| 5. Interactividad | Eventos de clic y selección en Plotly | [`02-eventos-clic/`](05-interactividad/02-eventos-clic/) |
| 5. Interactividad | Sliders y dropdowns: selectores y periodos | [`03-sliders-dropdowns/`](05-interactividad/03-sliders-dropdowns/) |
| 5. Interactividad | Rangeslider y selector de rangos en Plotly | [`04-rangeslider/`](05-interactividad/04-rangeslider/) |
| 5. Interactividad | Animaciones en Plotly: frames y transiciones | [`05-animaciones/`](05-interactividad/05-animaciones/) |
| 6. Aplicaciones con Dash | Introducción a Dash: arquitectura y primeros pasos | [`01-dash-introduccion/`](06-dash/01-dash-introduccion/) |
| 6. Aplicaciones con Dash | Callbacks en Dash: reactividad con Input, Output y State | [`02-dash-callbacks/`](06-dash/02-dash-callbacks/) |
| 6. Aplicaciones con Dash | Layouts en Dash: HTML, dcc y diseño de interfaces | [`03-dash-layouts/`](06-dash/03-dash-layouts/) |
| 6. Aplicaciones con Dash | Componentes Dash: tablas, selectores y más | [`04-dash-componentes/`](06-dash/04-dash-componentes/) |
| 6. Aplicaciones con Dash | Aplicaciones multi-página en Dash | [`05-dash-multi-pagina/`](06-dash/05-dash-multi-pagina/) |
| 6. Aplicaciones con Dash | Despliegue de aplicaciones Dash: Render, Docker y producción | [`06-dash-despliegue/`](06-dash/06-dash-despliegue/) |
| 7. Integraciones | Integración con Pandas: DataFrames en Plotly Express | [`01-pandas/`](07-integraciones/01-pandas/) |
| 7. Integraciones | Plotly Express y Graph Objects: alto nivel y bajo nivel | [`02-express-graph-objects/`](07-integraciones/02-express-graph-objects/) |
| 7. Integraciones | Exportar y publicar: HTML, PNG, SVG y PDF | [`03-exportacion/`](07-integraciones/03-exportacion/) |
| 7. Integraciones | Integración con Streamlit: st.plotly_chart | [`04-streamlit/`](07-integraciones/04-streamlit/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y su código: un cuaderno sin salidas, una aplicación o un proyecto. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema está en la lección del curso.

Además de las lecciones, el repositorio tiene:

- [`practicas/`](01-introduccion-instalacion/practicas/) en cada módulo: prácticas nuevas, distintas de las lecciones y de los retos del curso, con el enunciado al principio y las comprobaciones al final, que fallan hasta que resuelves. Sus soluciones están en `soluciones/`.
- `chuleta.md` en [`02-graficos-basicos/01-analisis-tipos-graficos/`](02-graficos-basicos/01-analisis-tipos-graficos/), [`04-personalizacion/01-layouts-ejes/`](04-personalizacion/01-layouts-ejes/) y [`07-integraciones/03-exportacion/`](07-integraciones/03-exportacion/): la sintaxis que más se usa, en tabla.
- [`piezas/`](piezas/): piezas listas para llevarse a un proyecto propio, un cliente de descarga con reintentos y registro, un evaluador de figuras con su informe y un esqueleto de aplicación Dash, cada una con sus pruebas.

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-introduccion-instalacion/04-primer-grafico/ventas_diarias.ipynb > /dev/null
```

Las aplicaciones de Dash y Streamlit se arrancan con `python app.py` o `streamlit run app.py` y se abren en el navegador.

Cuatro detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos niveles arriba de cada lección, así que los cuadernos la buscan con `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Algunos cuadernos guardan su resultado (`ventas_diarias.html`, los PNG y los PDF de exportación). Esos ficheros no están en el repositorio: `.gitignore` los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan a leer un mensaje de error, y en el curso esas celdas fallan. Aquí el error se captura con `try` y `except`, se escribe su tipo y su motivo, y el cuaderno llega al final.
- **El PNG de la lección de exportar.** `write_image` necesita Kaleido y un Chrome o Chromium instalado. Si no lo hay, instálalo con `plotly_get_chrome`; el resto de las celdas funciona igual.

El flujo de comprobación está en [`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala las bibliotecas, descarga los datos, ejecuta todos los cuadernos, las soluciones de las prácticas y las pruebas de las piezas, y comprueba que las aplicaciones y las prácticas a rellenar compilan. Las prácticas, que se rellenan a mano, no se ejecutan en el flujo; lo que se ejecuta es su solución.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |

Las lecciones de los gráficos avanzados y las aplicaciones usan además los conjuntos de datos que trae Plotly (`px.data.gapminder()`, `px.data.iris()`, `px.data.tips()`), que se descargan con la biblioteca.

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo, cópialo y adáptalo.
