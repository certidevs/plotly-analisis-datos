# plotly-analisis-datos

Código, datos y prácticas del curso **Plotly para análisis de datos** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: los cuadernos de cada lección,
ejecutables de principio a fin con los datos de Brújula, y algún extra para
practicar. **No sustituye al curso**: las explicaciones, las capturas y los
retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con las extensiones de Python y Jupyter. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code y elige el entorno del proyecto en tus cuadernos
(*Select Kernel*). Los datos no se suben al repositorio: se descargan, porque
son grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Gráficos que se exploran | 4 | [`01-primeros-graficos`](01-primeros-graficos/) |
| 2. Informes interactivos | 4 | [`02-informes-interactivos`](02-informes-interactivos/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el cuaderno de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### Módulo 1. Gráficos que se exploran

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Tu primer gráfico interactivo | `01-primer-grafico-interactivo` | `ventas_diarias.ipynb` |
| Partes de una figura y diseño | `02-partes-de-una-figura` | `figura_diseno.ipynb` |
| Qué se lee al pasar el ratón | `03-informacion-emergente` | `informacion_emergente.ipynb` |
| Barras, distribuciones y jerarquías | `04-tipos-de-graficos` | `tipos_graficos.ipynb` y `chuleta.md` |

Al final del módulo hay una carpeta [`practicas/`](01-primeros-graficos/practicas/)
con tres prácticas nuevas y sus soluciones.

### Módulo 2. Informes interactivos

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Paneles y varios gráficos juntos | `01-paneles` | `paneles.ipynb` |
| Selectores y periodos | `02-selectores` | `selectores.ipynb` |
| Ventas en un mapa | `03-mapas` | `mapa_ventas.ipynb` |
| Exportar y publicar un gráfico | `04-exportar-y-publicar` | `exportar.ipynb` y `chuleta.md` |

Al final del módulo hay otra carpeta [`practicas/`](02-informes-interactivos/practicas/)
con tres prácticas nuevas y sus soluciones.

## Cómo se ejecuta el código

Los cuadernos se abren en VS Code y se ejecutan de arriba abajo. Desde la
terminal, para comprobar uno entero:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 01-primeros-graficos/01-primer-grafico-interactivo/ventas_diarias.ipynb > /dev/null
```

Tres detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** En este repositorio la carpeta `datos` está dos
  niveles arriba de cada lección, así que los cuadernos la buscan con
  `Path("../../datos")`. En tu proyecto `datos` está al lado del cuaderno.
- **Los ficheros que se generan.** Algunos cuadernos guardan su resultado
  (`ventas_diarias.html`, `paneles.html`, `selectores.html`, `mapa.html`,
  `informe.html` y los de peso medido). Esos ficheros no están en el
  repositorio: `.gitignore` los deja fuera.
- **Los errores a propósito.** Varias lecciones enseñan a leer un mensaje de
  error, y en el curso esas celdas fallan. Aquí el error se captura con `try`
  y `except`, se escribe su tipo y su motivo, y el cuaderno llega al final.
- **El PNG de la lección de exportar.** `write_image` necesita Kaleido y un
  Chrome o Chromium instalado. Si no lo hay, el cuaderno lo captura y te dice
  qué falta; el resto de las celdas funciona igual.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos y ejecuta todos los cuadernos del
repositorio. Las prácticas, que se rellenan a mano, solo se comprueban de que
compilan; lo que se ejecuta es su solución.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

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

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el
campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.