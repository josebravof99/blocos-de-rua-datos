# Cómo se construyó la base

La unidad de observación es una aparición de un bloco en la programación de una edición. El mismo nombre puede aparecer varias veces, incluso el mismo día. La versión 1.1.9 reúne 4.889 registros de 2018, 2019, 2020, 2023, 2024, 2025, 2026 y 2027. La serie carece de observaciones para 2021 y 2022 debido a la suspensión del carnaval de calle oficial por la pandemia de COVID-19.

## De la programación a la tabla

Las agendas de G1 aportaron los registros de 2018 y 2019. Para las demás ediciones se consultaron, según el año, portarias, anexos, programas municipales y otras referencias documentadas. Se reunieron los nombres, fechas, horarios y calles publicados y se incorporaron rectificaciones identificadas en fuentes posteriores. Por ejemplo, la revisión de 2024 añadió seis inclusiones posteriores al programa. Cada fila conserva el identificador disponible en el documento, las referencias empleadas y las limitaciones conocidas. Los balances municipales agregados no permiten confirmar la realización de cada desfile. [Procedimiento y rectificaciones por edición](../LEEME_fuentes_y_formato.txt)

## De la dirección al punto

Cuando había un punto publicado o indicado como tal, se conservó con su procedencia. Para otras ubicaciones se usaron direcciones, tramos de calle, intersecciones, referencias históricas o centroides territoriales. La clasificación distingue 1.078 puntos exactos según la fuente, 3.434 aproximados por calle o recorrido, 360 referencias territoriales y 17 coordenadas heredadas sin método documentado. Para juzgar un punto concreto hay que leer juntos el método, el proveedor, la dirección y las observaciones.

**Uso de inteligencia artificial y revisión humana.** Según la declaración del responsable del proyecto, se utilizó IA para proponer coordenadas, ayudar a normalizar campos y crear la aplicación. El responsable revisó la base consolidada para comprobar su corrección. Para cada registro, la evidencia disponible es la consignada en sus campos de fuente, método y verificación.

## Del punto al hexágono

La aplicación usa la latitud y la longitud consolidadas. Las proyecta a SIRGAS 2000 / UTM zona 23S (EPSG:31983) y asigna cada punto a la grilla regular. En la grilla incluida, los lados opuestos de cada hexágono están separados por 50 m. Para cada fecha y filtro de precisión se cuentan las celdas municipales con al menos un punto. Las seis celdas que comparten un lado con una celda ocupada permiten estudiar la proximidad. Los recorridos dibujados para 2026 son una capa documental aparte. [Ejemplo reproducible del mapa](diccionario.md#ejemplo-del-mapa)

## Qué queda abierto en la v1.1.9

Queda un punto fuera del municipio y tres direcciones rectificadas de 2025 requieren un cotejo adicional. La programación preaprobada de 2027 queda incluida. Los 181 casos que solo pudieron ubicarse por subprefectura tienen una referencia territorial de baja precisión. [Punto fuera del municipio](revision-v1.0.1.md) · [Última revisión de coordenadas de 2025](revision-v1.0.5.md) · [Inscripciones y calendario general de 2027](2027.md) · [Índice de cambios por versión](cambios-datos.md) La bitácora documenta también discrepancias territoriales y recorridos sin emparejamiento único. Antes de interpretar una celda como expuesta, conviene comprobar el origen del punto y cuánto cambia el resultado con el filtro de precisión. [Revisión de materiales](revision_material.md) · [Fuentes y permisos](permisos-datos.md)
