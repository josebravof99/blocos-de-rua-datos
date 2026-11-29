"""Abre una instancia existente o inicia el mapa en el navegador."""
import gzip
import hashlib
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import webbrowser
from pathlib import Path

GZ_URL = 'https://github.com/josebravof99/blocos-de-rua-datos/releases/download/v1.1.10/mapa.sqlite.gz'
GZ_SHA256 = '1e630155c812e4cc324f769400761fa7bb5c0ca1c0e38cdb6a319af3243301a9'
MAX_GZ_BYTES = 100 * 1024 * 1024
MAX_SQLITE_BYTES = 512 * 1024 * 1024


def _copy_limited(origen, salida, max_bytes, hasher=None):
    total = 0
    while True:
        bloque = origen.read(1 << 20)
        if not bloque:
            break
        total += len(bloque)
        if total > max_bytes:
            raise ValueError('El archivo excede el tamaño máximo permitido.')
        if hasher is not None:
            hasher.update(bloque)
        salida.write(bloque)


def descargar_grilla(destino_gz: Path):
    """Descarga mapa.sqlite.gz desde la Release y verifica su SHA-256."""
    print(f'Descargando grilla del mapa desde {GZ_URL} ...')
    with tempfile.NamedTemporaryFile(dir=destino_gz.parent, delete=False) as tmp:
        temporal = Path(tmp.name)
    try:
        hasher = hashlib.sha256()
        with urllib.request.urlopen(GZ_URL, timeout=120) as resp, temporal.open('wb') as salida:
            _copy_limited(resp, salida, MAX_GZ_BYTES, hasher=hasher)
        if hasher.hexdigest() != GZ_SHA256:
            raise ValueError('La verificación SHA-256 de mapa.sqlite.gz falló.')
        temporal.replace(destino_gz)
    finally:
        temporal.unlink(missing_ok=True)


def grilla_verificada(archivo: Path) -> bool:
    with archivo.open('rb') as entrada:
        if entrada.seek(0, 2) > MAX_GZ_BYTES:
            return False
        entrada.seek(0)
        return hashlib.file_digest(entrada, 'sha256').hexdigest() == GZ_SHA256


def preparar_base():
    datos = Path(__file__).resolve().parent / 'datos'
    destino = datos / 'v1.1.10' / 'mapa.sqlite'
    destino.parent.mkdir(exist_ok=True)
    if destino.exists():
        return
    origen_gz = datos / 'mapa.sqlite.gz'
    if not origen_gz.exists() or not grilla_verificada(origen_gz):
        descargar_grilla(origen_gz)
    with tempfile.NamedTemporaryFile(dir=destino.parent, delete=False) as tmp:
        temporal = Path(tmp.name)
    try:
        with gzip.open(origen_gz, 'rb') as origen, temporal.open('wb') as salida:
            _copy_limited(origen, salida, MAX_SQLITE_BYTES)
        temporal.replace(destino)
    finally:
        temporal.unlink(missing_ok=True)


def main():
    preparar_base()
    url = 'http://127.0.0.1:8765'
    try:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(url + '/api/meta', timeout=2) as response:
            if response.status != 200:
                raise OSError('Servidor no disponible')
        webbrowser.open(url)
        print('Se abrió el mapa que ya está en ejecución.')
    except OSError:
        subprocess.run([sys.executable, str(Path(__file__).with_name('servidor.py')), '--open'], check=True)


if __name__ == '__main__':
    main()
