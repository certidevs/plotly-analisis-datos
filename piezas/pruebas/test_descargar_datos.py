"""Pruebas del cliente de descarga.

Se ejecutan sin red: `descargar` acepta un `abrir` y un `dormir` de adorno.

    uv run python piezas/pruebas/test_descargar_datos.py
"""

import io
import sys
import tempfile
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from descargar_datos import configurar_registro, descargar  # noqa: E402

REGISTRO = configurar_registro("pruebas-descarga")
CONTENIDO = b"pedido_id,fecha\n1,2024-01-01\n"


class RespuestaFalsa(io.BytesIO):
    """Finge la respuesta de urlopen: se lee en bloques y se cierra."""


def abrir_ok(url):
    assert url == "https://ejemplo.com/datos.csv"
    return RespuestaFalsa(CONTENIDO)


def abrir_que_falla_dos_veces(url):
    abrir_llamadas.contador += 1
    if abrir_llamadas.contador < 3:
        raise urllib.error.URLError("servicio caído")
    return RespuestaFalsa(CONTENIDO)


class Contador:
    contador = 0


abrir_llamadas = Contador()


def prueba_descarga_directa():
    with tempfile.TemporaryDirectory() as temporal:
        destino = Path(temporal) / "datos.csv"
        salir = descargar("https://ejemplo.com/datos.csv", destino,
                          registro=REGISTRO, abrir=abrir_ok, dormir=lambda s: None)
        assert salir.exists(), "El fichero no se ha creado"
        assert salir.read_bytes() == CONTENIDO, "El contenido no cuadra"
    print("prueba_descarga_directa: OK")


def prueba_reintentos_hasta_charlar():
    abrir_llamadas.contador = 0
    esperas = []
    with tempfile.TemporaryDirectory() as temporal:
        destino = Path(temporal) / "datos.csv"
        descargar("https://ejemplo.com/datos.csv", destino, registro=REGISTRO,
                  intentos=5, espera=0.5, abrir=abrir_que_falla_dos_veces,
                  dormir=esperas.append)
        assert abrir_llamadas.contador == 3, f"Han hecho falta 3 intentos: {abrir_llamadas.contador}"
    assert esperas == [0.5, 1.0], f"La espera crece el doble: {esperas}"
    print("prueba_reintentos_hasta_charlar: OK")


def prueba_todos_los_intentos_fallan():
    def abrir_nunca(url):
        raise urllib.error.URLError("fuera de servicio")

    with tempfile.TemporaryDirectory() as temporal:
        destino = Path(temporal) / "datos.csv"
        try:
            descargar("https://ejemplo.com/datos.csv", destino, registro=REGISTRO,
                      intentos=3, espera=0.1, abrir=abrir_nunca, dormir=lambda s: None)
        except urllib.error.URLError:
            pass
        else:
            raise AssertionError("Debía haber lanzado el error")
        assert not destino.exists(), "No debe quedar un fichero a medias"
    print("prueba_todos_los_intentos_fallan: OK")


if __name__ == "__main__":
    prueba_descarga_directa()
    prueba_reintentos_hasta_charlar()
    prueba_todos_los_intentos_fallan()
    print("Todas las pruebas del cliente de descarga pasan")
