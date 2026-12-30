# Cuba saqueada: calculador de datos

Programas y datos con que se hicieron los mapas, los gráficos y los cálculos de la columna «Cuba saqueada», publicada en Kitus.

**El código fue escrito por Claude, inteligencia artificial de Anthropic**, bajo la dirección del autor de la columna.

## Qué hay

- `calculadora.py`: rehace las cuentas propias de la columna y las compara con lo que dice el texto.
- `datos.csv`: cada dato que usa el calculador, con su fuente.
- `datos/graficos.csv`: todas las cifras de los gráficos, con periodo, unidad, fuente y advertencias.
- `datos/establecimientos.csv`: los 158 establecimientos con tipo, coordenadas y provincia.
- `datos/fuentes.csv`: las 118 notas de la columna, con sus enlaces.
- `v8/portada2.py`: dibuja la ilustración de portada.
- `v8/academicas.py`: dibuja las figuras de la columna. Las cifras de cada gráfico están escritas dentro de la función que lo dibuja, y su fuente aparece al pie de la figura y en las notas del texto.
- `v8/laminas.py` y `v8/afiche.py`: funciones de apoyo, cartografía y estilo.
- `puntos-mapa.json`: ubicación de los 158 establecimientos del conglomerado militar que muestran los mapas, 92 de ellos hoteles.
- `fuentes/`: cartografía base y símbolos.

## Cómo usarlo

```
python -X utf8 calculadora.py
```

El calculador solo necesita Python 3. Los gráficos requieren además `shapely`, `numpy`, `pillow` y Google Chrome. La ruta de Chrome está escrita para Windows en `v8/academicas.py`.

```
python -X utf8 v8/academicas.py            # todas las figuras
python -X utf8 v8/academicas.py cercada    # solo una
```

El resultado queda en `figuras-acad/`. La portada queda en `figuras-v8/`.

## Origen de los datos

- Natural Earth, dominio público.
- geoBoundaries, división administrativa de Cuba, licencia ODbL.
- © Colaboradores de OpenStreetMap, licencia ODbL.
- Símbolos Maki y Temaki, CC0.

## Límites

- Los establecimientos son solo los que se pudieron ubicar en OpenStreetMap; no es un inventario completo.
- Las estimaciones de Gini usan métodos distintos y no son estrictamente comparables.
- Los precios de vivienda son pedidos en avisos, no ventas.
- No se incluyen copias de los artículos citados, solo sus enlaces.
