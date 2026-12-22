# Módulo 6. Aplicaciones con Dash

Aplicaciones web con Dash: arquitectura, callbacks, layouts, componentes,
varias páginas y despliegue con Gunicorn y Docker.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Introducción a Dash: arquitectura y primeros pasos | [`01-dash-introduccion`](01-dash-introduccion/) | `app.py` |
| Callbacks en Dash: reactividad con Input, Output y State | [`02-dash-callbacks`](02-dash-callbacks/) | `app.py` |
| Layouts en Dash: HTML, dcc y diseño de interfaces | [`03-dash-layouts`](03-dash-layouts/) | `app.py` |
| Componentes Dash: tablas, selectores y más | [`04-dash-componentes`](04-dash-componentes/) | `app.py` |
| Aplicaciones multi-página en Dash | [`05-dash-multi-pagina`](05-dash-multi-pagina/) | `app.py` y `pages/` |
| Despliegue de aplicaciones Dash: Render, Docker y producción | [`06-dash-despliegue`](06-dash-despliegue/) | `app.py`, `requirements.txt`, `Procfile` y `Dockerfile` |

Estas lecciones son aplicaciones, no cuadernos: se arrancan con
`python app.py` y se abren en el navegador. El flujo de comprobación solo
verifica que compilan, porque arrancan un servidor.

Además de las lecciones hay una carpeta [`practicas/`](practicas/) con
prácticas nuevas y sus soluciones en `practicas/soluciones/`.

Antes de ejecutar nada, desde la carpeta del repositorio:

```bash
uv sync
```
