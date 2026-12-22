# Exportar y publicar: HTML, PNG, SVG y PDF

`exportacion.ipynb`: exporta figuras con `write_html` e `write_image`,
controla resolución y dimensiones y guarda varias figuras en una página.
`write_image` necesita Kaleido y un Chrome o Chromium instalado; si falta,
el cuaderno lo captura y te dice qué falta.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout exportacion.ipynb > /dev/null
```
