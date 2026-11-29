# Blocos de rua de São Paulo

Programación del carnaval de calle de São Paulo y mapa de hexágonos para explorar los desfiles por fecha y territorio.

**4.889 registros** · **8 ediciones** · **780 registros preaprobados para 2027**

**[Descargar Excel](https://github.com/josebravof99/blocos-de-rua-datos/releases/download/v1.1.11/BlocosdeRuaData.xlsx)** · **[Descargar CSV](https://github.com/josebravof99/blocos-de-rua-datos/releases/download/v1.1.11/blocos.csv)** · **[Descargar la aplicación en ZIP](https://github.com/josebravof99/blocos-de-rua-datos/archive/refs/tags/v1.1.11.zip)** · [Cómo instalarla](#instalar-la-aplicación)

[![Mapa de São Paulo con los desfiles del 7 de febrero de 2026 y sus hexágonos vecinos](docs/atlas-sao-paulo.png)](docs/atlas-sao-paulo.png)

*Vista de la aplicación con la grilla de 300 m. Haz clic en la captura para ampliarla.*

## Cómo se ve la base

Cada fila documenta una aparición de un bloco en la programación publicada. Un bloco puede figurar en varias fechas o ediciones. Estos son tres registros del consolidado.

| Bloco | Fecha | Inicio del desfile | Subprefectura publicada | Precisión de la ubicación |
| --- | --- | --- | --- | --- |
| Integrafolia | 2026-02-07 | 10:00 | Capela do Socorro | Exacta según la fuente |
| Te Pego no Cantinho | 2027-02-14 | 14:00 | Butantã | Aproximada por recorrido |
| Mensageiros do Reggae | 2027-02-06 | 13:15 | Butantã | Referencia territorial |


El CSV reúne las **28 columnas** en una tabla. En el Excel, la hoja **Consolidado** contiene los registros y **Fuentes** documenta su procedencia. Para evaluar si hay evidencia de que un desfile se realizó, consulta **Estado de verificación**. [Diccionario de columnas](docs/diccionario.md) · [Cómo se construyó la base](docs/construccion.md)

<details>
<summary>Ver cobertura por año y precisión de las coordenadas</summary>

| Edición | Registros |
| --- | ---: |
| 2018 | 491 |
| 2019 | 545 |
| 2020 | 716 |
| 2023 | 480 |
| 2024 | 536 |
| 2025 | 712 |
| 2026 | 629 |
| 2027 | 780 |


| Ubicación disponible | Registros |
| --- | ---: |
| Punto exacto según la fuente | 1.078 |
| Aproximación por dirección, calle o recorrido | 3.434 |
| Centroide o punto representativo de barrio o subprefectura | 360 |
| Coordenada heredada sin método documentado | 17 |

La serie carece de observaciones de 2021 y 2022 por la suspensión del carnaval de calle oficial durante la pandemia. Un punto permanece fuera del municipio. [Fuentes y límites](LEEME_fuentes_y_formato.txt) · [Cotejo de ubicaciones exteriores](docs/revision-v1.0.1.md)

</details>

## Programación de 2027

La Portaria 008/2026 recoge **780 registros preaprobados**. Todos tienen una referencia espacial: **599** por calle o recorrido y **181** por subprefectura. En la aplicación, el filtro inicial de análisis usa las referencias de calle o recorrido. Selecciona **Todas** para incluir las territoriales. [Programación y fuentes de 2027](docs/2027.md)

## Explorar el mapa

- **Filtra los desfiles** por fecha, distrito, subprefectura, nombre o precisión de las coordenadas.
- **Consulta un hexágono y sus seis vecinos**. La grilla inicial es de 50 m y la capa de 2026 incluye 511 recorridos.
- **Descarga el panel por hexágono y día**, con todas las celdas o solo las que contienen un bloco y sus vecinas.

[Guía de la aplicación y las exportaciones](aplicacion/LEEME.md) · [Ejemplo reproducible del mapa](docs/diccionario.md#ejemplo-del-mapa) · [Índice de cambios por versión](docs/cambios-datos.md)

## Instalar la aplicación

La v1.1.11 verifica la huella SHA-256 del mapa comprimido cuando lo descarga o reutiliza.

Descarga y descomprime el [proyecto completo](https://github.com/josebravof99/blocos-de-rua-datos/archive/refs/tags/v1.1.11.zip). Abre una terminal en la carpeta del README. Los siguientes comandos crean un entorno virtual con Python 3.14 e instalan allí las dependencias.

**Windows (PowerShell)**

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r aplicacion/requirements.txt
.\.venv\Scripts\python.exe aplicacion/iniciar.py
```

**macOS o Linux**

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install -r aplicacion/requirements.txt
.venv/bin/python aplicacion/iniciar.py
```

Para volver a abrir la aplicación, repite el último comando. En el primer inicio, la aplicación descarga la grilla si hace falta, comprueba su huella SHA-256 y la descomprime. El servidor escucha en la dirección local [127.0.0.1:8765](http://127.0.0.1:8765). Los puntos, las consultas y las exportaciones se procesan en tu equipo. Para dibujar el fondo de calles, el navegador solicita a OpenStreetMap los mosaicos de la zona visible. La revisión del 24 de noviembre de 2026 documenta las correcciones del servidor y las pruebas realizadas con el mapa. [Informe de seguridad de la app local](docs/seguridad.md)

## Cómo usar y citar esta versión

Si usas la base de datos en un artículo o proyecto, puedes citar la versión que descargaste. Para la v1.1.11, la referencia es:

> Bravo Fernández, José & Antonia Romero. *Blocos de rua de São Paulo: base consolidada de desfiles y coordenadas* (v1.1.11) [conjunto de datos]. 29 de noviembre de 2026. GitHub. [Publicación v1.1.11](https://github.com/josebravof99/blocos-de-rua-datos/releases/tag/v1.1.11)

**BibTeX**

```bibtex
@Manual{BravoFernandez2026Blocos,
  author = {Bravo Fernández, José and Romero, Antonia},
  title = {Blocos de rua de São Paulo: base consolidada de desfiles y coordenadas},
  year = {2026},
  month = nov,
  note = {Conjunto de datos, versión 1.1.11},
  url = {https://github.com/josebravof99/blocos-de-rua-datos/releases/tag/v1.1.11}
}
```

[Metadatos de citación en GitHub](CITATION.cff)

## Licencias y atribución

El **código original de la aplicación** se distribuye bajo MIT. Puedes usarlo, modificarlo y distribuirlo, incluso comercialmente, conservando los avisos de copyright y de licencia en las copias o partes sustanciales. Leaflet conserva su licencia BSD de dos cláusulas. [Licencia MIT de la aplicación](aplicacion/LICENSE) · [Licencia de Leaflet](aplicacion/web/vendor/LICENSE)

Para compartir registros, recorridos, mapas o capturas, consulta las condiciones de la fuente correspondiente. [Fuentes y permisos de la base de datos](docs/permisos-datos.md)

## Reportar problemas

Si encuentras un error en un registro, indica la versión, el año, el nombre del bloco y el ID de fuente si está disponible. Para un problema de la aplicación, describe los pasos para reproducirlo y tu sistema operativo. [Abrir un reporte en GitHub](https://github.com/josebravof99/blocos-de-rua-datos/issues)
