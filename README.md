# Blocos de rua de São Paulo

¿Cuándo y dónde se programaron los desfiles del carnaval de calle de São Paulo? Esta base reúne **4.889 registros** de ocho ediciones (2018–2020 y 2023–2027). Cada fila corresponde a una aparición de un bloco en una fuente. Un mismo bloco puede figurar en distintas fechas o ediciones. **2027 incorpora 780 desfiles preaprobados según la Portaria 008/2026.** [Programación y fuentes de 2027](docs/2027.md)

**[Descargar la base en Excel](https://github.com/josebravof99/blocos-de-rua-datos/releases/download/v1.1.9/BlocosdeRuaData.xlsx)** · **[Descargar el CSV consolidado](https://github.com/josebravof99/blocos-de-rua-datos/releases/download/v1.1.9/blocos.csv)** · **[Instalar la aplicación](#instalar-la-aplicación)**

Para consultar los registros basta con abrir el Excel o importar el CSV en tu herramienta habitual. Puedes hacerlo sin instalar Python ni ejecutar la app. [Fuentes y permisos de los datos](docs/permisos-datos.md)

[![Mapa de São Paulo del 7 de febrero de 2026, con los desfiles y sus hexágonos vecinos en una grilla de 300 metros](docs/atlas-sao-paulo.png)](https://raw.githubusercontent.com/josebravof99/blocos-de-rua-datos/main/docs/atlas-sao-paulo.png)

[Ver la captura a tamaño completo · 1918 × 916 píxeles](https://raw.githubusercontent.com/josebravof99/blocos-de-rua-datos/main/docs/atlas-sao-paulo.png)

## Qué contiene la base

El CSV reúne los ocho años en una sola tabla de 28 columnas. En el Excel, la hoja **Consolidado** contiene los registros y **Fuentes** documenta su procedencia. Para seguir una corrección, busca el bloco y la fecha, consulta la referencia directa y lee la observación de esa fila.

| Ubicación disponible | Registros |
| --- | ---: |
| Punto exacto según la fuente | 1.078 |
| Aproximación por dirección, calle o recorrido | 3.434 |
| Centroide o punto representativo de barrio o subprefectura | 360 |
| Coordenada heredada sin método documentado | 17 |

El campo **Estado de verificación** indica qué se sabe sobre cada desfile. La cobertura depende de las fuentes disponibles. En particular, **2021 y 2022 quedan fuera de la serie** por la suspensión del carnaval de calle oficial durante la pandemia de COVID-19. [Fuentes, correcciones y límites](LEEME_fuentes_y_formato.txt)

La v1.0.2 incorpora las rectificaciones de programación de 2025. [Consultar los 38 renglones de los cinco anexos](docs/revision-v1.0.2.md)

La v1.0.3 actualiza 20 puntos con cartografía municipal. [Cotejo de las 33 direcciones](docs/revision-v1.0.3.md)

[Cotejo de los 13 casos de 2025 en v1.0.4](docs/revision-v1.0.4.md) · [Programación y fuentes de 2027](docs/2027.md)

[Revisión de los siete casos de 2025 en v1.0.5](docs/revision-v1.0.5.md) · [Correcciones de formato y codificación en v1.1.9](docs/revision-v1.1.9.md)

## Cómo usar y citar esta versión

[Cómo se construyó la base y cómo se utilizó IA](docs/construccion.md) · [Diccionario de las 28 columnas y ejemplo del mapa](docs/diccionario.md)

Si usas la base de datos en un artículo o proyecto, puedes citar la versión que descargaste. Para la v1.1.9, la referencia es:

> Bravo Fernández, José & Antonia Romero. *Blocos de rua de São Paulo: base consolidada de desfiles y coordenadas* (v1.1.9) [conjunto de datos]. 28 de noviembre de 2026. GitHub. [Publicación v1.1.9](https://github.com/josebravof99/blocos-de-rua-datos/releases/tag/v1.1.9)

**BibTeX**

```bibtex
@Manual{BravoFernandez2026Blocos,
  author = {Bravo Fernández, José and Romero, Antonia},
  title = {Blocos de rua de São Paulo: base consolidada de desfiles y coordenadas},
  year = {2026},
  month = nov,
  note = {Conjunto de datos, versión 1.1.9},
  url = {https://github.com/josebravof99/blocos-de-rua-datos/releases/tag/v1.1.9}
}
```

[Metadatos de citación en GitHub](CITATION.cff)

[Índice de cambios de los datos por versión](docs/cambios-datos.md)

## Explorar el mapa

La aplicación abre con una grilla de **50 metros** y permite filtrar por fecha, distrito, subprefectura, nombre y precisión de la coordenada. Al seleccionar un hexágono puedes consultar los blocos de esa celda y su relación con las seis celdas vecinas. La capa de 2026 añade **511 recorridos** vinculados a registros de ese año.

Para comparar lugares en una misma fecha, descarga el **panel por hexágono y día**. Puedes incluir las celdas con cero registros o limitar la descarga a las que contienen un bloco y sus vecinas. Tras corregir nueve ubicaciones, un punto sigue fuera del municipio. [Cotejo de los diez casos y de las rectificaciones de 2025](docs/revision-v1.0.1.md) [Guía del mapa y las exportaciones](aplicacion/LEEME.md)

## Instalar la aplicación

Descarga y descomprime el [proyecto completo](https://github.com/josebravof99/blocos-de-rua-datos/archive/refs/tags/v1.1.9.zip). Abre una terminal en la carpeta del README. Los siguientes comandos crean un entorno virtual con Python 3.14 e instalan allí las dependencias.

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

Para volver a abrir la aplicación, repite el último comando. El primer inicio descomprime la grilla. El servidor escucha en la dirección local [127.0.0.1:8765](http://127.0.0.1:8765). Los puntos, las consultas y las exportaciones se procesan en tu equipo. Para dibujar el fondo de calles, el navegador solicita a OpenStreetMap los mosaicos de la zona visible. La revisión del 24 de noviembre de 2026 documenta las correcciones del servidor y las pruebas realizadas con el mapa. [Informe de seguridad de la app local](docs/seguridad.md)

## Licencias y atribución

El **código original de la aplicación** se distribuye bajo MIT. Puedes usarlo, modificarlo y distribuirlo, incluso comercialmente, conservando los avisos de copyright y de licencia en las copias o partes sustanciales. Leaflet conserva su licencia BSD de dos cláusulas. [Licencia MIT de la aplicación](aplicacion/LICENSE) · [Licencia de Leaflet](aplicacion/web/vendor/LICENSE)

Para compartir registros, recorridos, mapas o capturas, consulta las condiciones de la fuente correspondiente. [Fuentes y permisos de la base de datos](docs/permisos-datos.md)

## Reportar problemas

Si encuentras un error en un registro, indica la versión, el año, el nombre del bloco y el ID de fuente si está disponible. Para un problema de la aplicación, describe los pasos para reproducirlo y tu sistema operativo. [Abrir un reporte en GitHub](https://github.com/josebravof99/blocos-de-rua-datos/issues)
