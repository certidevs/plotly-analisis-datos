"""Cliente de descarga con reintentos y registro.

Pieceza lista para llevarse a un proyecto propio: descarga un fichero de una
URL con varios intentos, espera creciente entre ellos y deja constancia de
cada paso en el registro. Es la pieza que podría haber detrás de un
`datos/descargar.py` de verdad, con orígenes que fallan a ratos.

Uso desde tu proyecto:

    from piezas.descargar_datos import configurar_registro, descargar

    registro = configurar_registro("mi_proyecto")
    descargar("https://ejemplo.com/datos.csv", "datos.csv", registro=registro)

Las pruebas están en `piezas/pruebas/test_descargar_datos.py`.
"""

import logging
import time
import urllib.error
import urllib.request
from pathlib import Path


def configurar_registro(nombre: str, nivel: int = logging.INFO) -> logging.Logger:
    """Devuelve un registro con salida legible y sin repetirse."""
    registro = logging.getLogger(nombre)
    if not registro.handlers:
        manejador = logging.StreamHandler()
        manejador.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
        registro.addHandler(manejador)
    registro.setLevel(nivel)
    registro.propagate = False
    return registro


def descargar(
    url: str,
    destino: str | Path,
    registro: logging.Logger | None = None,
    intentos: int = 3,
    espera: float = 1.0,
    abrir=urllib.request.urlopen,
    dormir=time.sleep,
) -> Path:
    """Descarga `url` y la guarda en `destino`, con reintentos.

    Prueba hasta `intentos` veces; entre intento y intento espera
    `espera`, `2 * espera`, `4 * espera`... Segundos. Si todos los intentos
    fallan, lanza el último error. `abrir` y `dormir` se pueden sustituir en
    las pruebas para no tocar la red ni esperar de verdad.
    """
    destino = Path(destino)
    registro = registro or logging.getLogger(__name__)
    ultimo_error: Exception | None = None
    for intento in range(1, intentos + 1):
        try:
            registro.info("Descargando %s (intento %d de %d)", url, intento, intentos)
            with abrir(url) as respuesta, destino.open("wb") as fichero:
                while True:
                    trozo = respuesta.read(65536)
                    if not trozo:
                        break
                    fichero.write(trozo)
            registro.info("Descargado %s (%d bytes)", destino, destino.stat().st_size)
            return destino
        except (urllib.error.URLError, OSError, ValueError) as error:
            ultimo_error = error
            registro.warning("Intento %d falló: %s", intento, error)
            if intento < intentos:
                dormir(espera * (2 ** (intento - 1)))
    assert ultimo_error is not None
    registro.error("No se pudo descargar %s tras %d intentos", url, intentos)
    raise ultimo_error
