"""Abre una instancia existente o inicia el mapa en el navegador."""
import gzip
import shutil
import tempfile
import subprocess
import sys
import urllib.request
import webbrowser
from pathlib import Path

GZ_URL = 'https://github.com/josebravof99/blocos-de-rua-datos/releases/download/v1.1.9/mapa.sqlite.gz'


def descargar_grilla(destino_gz: Path):
    """Descarga mapa.sqlite.gz desde la Release si no está incluido en el clon."""
    print(f'Descargando grilla del mapa desde {GZ_URL} ...')
    with tempfile.NamedTemporaryFile(dir=destino_gz.parent, delete=False) as tmp:
        temporal = Path(tmp.name)
    try:
        with urllib.request.urlopen(GZ_URL, timeout=120) as resp, temporal.open('wb') as salida:
            shutil.copyfileobj(resp, salida)
        temporal.replace(destino_gz)
    finally:
        temporal.unlink(missing_ok=True)


def preparar_base():
    datos = Path(__file__).resolve().parent / 'datos'
    destino = datos / 'v1.1.9' / 'mapa.sqlite'
    destino.parent.mkdir(exist_ok=True)
    if destino.exists():
        return
    origen_gz = datos / 'mapa.sqlite.gz'
    if not origen_gz.exists():
        descargar_grilla(origen_gz)
    with tempfile.NamedTemporaryFile(dir=destino.parent, delete=False) as tmp:
        temporal = Path(tmp.name)
    try:
        with gzip.open(origen_gz, 'rb') as origen, temporal.open('wb') as salida:
            shutil.copyfileobj(origen, salida)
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
