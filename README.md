# Bosque modular para imprimir en FDM

Árboles que imitan especies reales, hechos con **pocas piezas distintas** que se repiten. Crecen **agregando piezas**: el mismo juego arma un arbolito de 12 cm o uno de más de un metro.

- **Visor 3D en línea:** https://javiglesias2.github.io/arbol-navidad/ (elegís especie y altura, y te da la lista de piezas y la tabla de armado)
- Los STL listos para imprimir están en `stl/`.
- Las tablas de armado y la cantidad de piezas por altura están en [ARMADO.md](ARMADO.md).

| | Abeto | Pehuén adulto | Pehuén joven | Raulí |
|---|---|---|---|---|
| Nombre científico | *Abies* | *Araucaria araucana* | *Araucaria araucana* | *Nothofagus alpina* |
| De dónde es | hemisferio norte; el árbol de Navidad clásico | Neuquén y el sur de Chile: Moquehue, Aluminé, Caviahue | igual que el adulto: es el mismo árbol con menos años | bosque andino; en la Argentina, sobre todo la cuenca del lago Lácar (San Martín de los Andes) |
| Forma | cono tupido desde el suelo | tronco desnudo y copa de paraguas | cono desde el suelo, con pisos de ramas separados y las puntas hacia arriba | tronco recto y copa ovalada |
| Alturas | 16 a 148 cm | 12 a 123 cm | 16 a 141 cm | 15 a 135 cm |
| Piezas a unos 50 cm | 122 | 243 | 139 | 200 |
| Color | verde oscuro | verde oscuro, tronco gris | verde claro, tronco verde oliva | verde claro, o rojo y naranja para el otoño |

> **Todavía no se imprimió ninguna pieza.** Los encastres, los choques entre piezas y los voladizos están controlados por cálculo. Antes de imprimir en serie, hacé la prueba de [Ajuste de los encastres](#ajuste-de-los-encastres).

## Las piezas

Todos los árboles usan el mismo encastre, así que varias piezas se comparten: la base y la estrella sirven para todos, el tronco con zócalos para el abeto y el raulí, y la horqueta para los dos pehuenes.

| Archivo | Qué es | Abeto | Pehuén adulto | Pehuén joven | Raulí | Cómo se imprime | Medida (mm) |
|---|---|:-:|:-:|:-:|:-:|---|---|
| `base.stl` | Tocón con 5 raíces y agujeros para tornillos | ● | ● | ● | ● | apoyada | 124 × 127 × 31 |
| `estrella.stl` | Estrella con espiga (opcional) | ● | ● | ● | ● | acostada | 42 × 48 × 6 |
| `tronco.stl` | Tronco con 6 zócalos en espiral | ● | | | ● | parado | 39 × 37 × 49 |
| `rama_ext.stl` | Tramo de rama | ● | | | | acostado | 73 × 40 × 5 |
| `rama_y.stl` y `rama_y_espejo.stl` | Bifurcación y su espejo | ● | | | | acostado | 74 × 40 × 7 |
| `rama_punta.stl` | Punta de rama | ● | | | | acostado | 62 × 36 × 3 |
| `copa.stl` | Copa | ● | | | | parada | 64 × 60 × 103 |
| `pehuen_tronco.stl` | Tronco desnudo con corteza en placas | | ● | | | parado | 22 × 22 × 49 |
| `pehuen_verticilo.stl` | Tronco con una corona de 5 zócalos | | ● | | | parado | 36 × 38 × 34 |
| `pehuen_rama.stl` | Tramo de rama | | ● | | | acostado | 54 × 16 × 8 |
| `pehuen_horqueta.stl` | Tramo con dos brotes enfrentados (simétrica, sin espejo) | | ● | ● | | acostado | 54 × 38 × 8 |
| `pehuen_punta.stl` | Punta de rama | | ● | | | acostado | 55 × 13 × 8 |
| `pehuen_copa.stl` | Copa | | ● | | | parada | 102 × 106 × 66 |
| `pehuen_pina.stl` | Piña con piñones (opcional, reemplaza una punta) | | ● | | | como viene, enchufe para arriba | 22 × 22 × 25 |
| `pehuen_joven_tronco.stl` | Tronco vestido de hojas, con una corona de 5 zócalos | | | ● | | parado | 40 × 41 × 59 |
| `pehuen_joven_rama.stl` | Tramo de rama; baja un poco, para que las ramas largas queden tendidas | | | ● | | acostado | 54 × 16 × 8 |
| `pehuen_joven_punta.stl` | Punta de rama curvada hacia arriba | | | ● | | de costado, como viene | 60 × 34 × 9 |
| `pehuen_joven_copa.stl` | Copa con guía larga y dos coronas chicas | | | ● | | parada | 75 × 78 × 105 |
| `tronco_liso.stl` | Tronco sin zócalos | | | | ● | parado | 21 × 21 × 49 |
| `rauli_rama.stl` | Tramo de rama | | | | ● | acostado | 74 × 49 × 5 |
| `rauli_rama_y.stl` y `rauli_rama_y_espejo.stl` | Bifurcación y su espejo | | | | ● | acostado | 74 × 41 × 5 |
| `rauli_punta.stl` | Punta de rama | | | | ● | acostado | 60 × 45 × 3 |
| `rauli_copa.stl` | Copa | | | | ● | parada | 89 × 82 × 96 |

Los STL ya vienen en la posición de impresión.

### Cómo logran parecer árboles reales

- **Abeto**: cada rama es un ramillete con agujas individuales. Sale hacia arriba (20°) y baja 5° por tramo, así las ramas largas se arquean. Los zócalos siguen el ángulo áureo (137,5°), sin columnas de ramas alineadas.
- **Pehuén adulto**: las ramas salen en coronas de cinco a la misma altura, casi horizontales, y suben 6,5° por tramo como un candelabro. Cada corona gira 36° y cae en los huecos de la anterior. Las hojas son triángulos con quilla que visten toda la rama y la corteza está dividida en placas irregulares.
- **Pehuén joven**: el tronco también lleva hojas y queda a la vista entre piso y piso. Las ramas salen a 20°; los tramos rectos bajan 11° y las horquetas suben 6,5°, así las ramas largas se aplanan en vez de irse para arriba. Cada punta dobla 45° hacia el cielo.
- **Raulí**: hojas anchas con nervio central y nervaduras en relieve, alternadas en cada ramita. Las ramas suben 5° por tramo y se vuelven a acortar en el tercio de abajo, y eso da la copa ovalada.

## Impresión

- **Material**: PLA para árboles chicos. De 80 cm para arriba conviene **PETG** en las ramas: el PLA se deforma con el tiempo bajo carga y con calor.
- **Boquilla 0,4 mm, capa 0,2 mm** (0,15 mm da hojas más prolijas). Las agujas del abeto miden 0,9 → 0,45 mm de ancho: usá el generador de perímetros *Arachne* (viene por defecto en PrusaSlicer, OrcaSlicer y Cura) para que no desaparezcan.
- **Relleno**: el que venga en las ramas, que salen casi enteras con perímetros. Tronco y base: 20–30 %.
- **Sin soportes** en ninguna pieza. En las ramas, lo único que queda en el aire son los techos de los zócalos, puentes de unos 5 mm. En las copas de los pehuenes y del raulí, la cara de abajo de algunas hojas pasa los 45° en tramos cortos: puede quedar algo rugosa. Ahí ayudan una capa fina y buena ventilación.
- La **punta curva** del pehuén joven se imprime de costado, tal como viene: la curva queda dibujada en la cama y las capas corren a lo largo de la rama. Apoya en una franja angosta; si se despega, agregale un borde (*brim*) de 3 mm.
- Las ramas de los pehuenes llevan un dibujo grabado en la cara que apoya, para que tampoco esa cara quede lisa.

### Ajuste de los encastres

Todos los encastres de rama son el mismo enchufe octogonal de 6 × 2,6 mm con **0,15 mm de holgura por lado**. Antes de imprimir en serie, probá **un tronco con zócalos + un tramo de rama + una punta** de la especie que elijas:

- Si entra duro, subí `CL` a 0,2 en `arbol.py` y regenerá.
- Si queda flojo, bajá a 0,1, o poné una gota de pegamento.

El encastre tronco-tronco (la "D") usa `CL_T = 0,2` mm radial.

## Armado

1. Encastrá el primer tronco en la base. La "D" deja una sola posición.
2. Apilá los troncos: primero los lisos y después los que llevan ramas. [ARMADO.md](ARMADO.md) dice cuántos según la altura.
3. Armá cada rama según la tabla y enchufala hasta el tope en su zócalo. La tabla cuenta los tramos **desde arriba**. El enchufe entra también dado vuelta, así que fijate: la cara plana va hacia abajo y, en el pehuén joven, las puntas curvas van con la curva hacia arriba.
4. Poné la copa y, si querés, la estrella (la espiga es cuadrada: elegí hacia dónde mira).
5. **En árboles altos**, pasá una varilla de 8 mm (de madera o roscada M8) por el agujero central y atornillá la base a una tabla con 5 tornillos de 4 mm. En el abeto y el pehuén joven, de 60 cm para arriba; en el pehuén adulto y el raulí, que tienen el peso arriba, desde unos 45 cm.

## Escala y límites

- Para un árbol más chico se puede imprimir todo a menor escala desde el laminador, pero las holguras también se achican: conviene editar `CL` dividiéndolo por la escala y regenerar. Por debajo del 75 %, las agujas quedan más finas de lo que imprime bien una boquilla de 0,4 mm.
- Cerca del metro la cantidad de piezas crece rápido: unas 600 para el abeto, 640 para el raulí, 660 para el pehuén joven y 970 para el adulto. Otra opción es imprimir un árbol mediano al 130–150 % (con `CL` corregido).

## Regenerar o modificar

`arbol.py` tiene el abeto y los encastres comunes; `pehuen.py`, `pehuen_joven.py` y `rauli.py`, cada uno de los otros árboles; `bosque.py` arma, controla y exporta. Usan Python 3.

```bash
python3 -m venv .venv && .venv/bin/pip install numpy manifold3d trimesh shapely
```

```bash
.venv/bin/python bosque.py stl
```

- `stl [pieza ...]`: genera los STL.
- `check [especie] [cm ...]`: arma el árbol completo y mide el solape de cada par de piezas cercanas.
- `overhang [pieza ...]`: informa los voladizos de más de 45° y las zonas que arrancarían en el aire.
- `visor` y `armado`: regeneran los datos del visor y ARMADO.md.

Los parámetros (holguras, inclinación, largo de los tramos) están al principio de cada archivo. Para ver el visor en tu PC, usá `python3 -m http.server` en esta carpeta y entrá a `/visor/`.

Para agregar una especie: un archivo con sus piezas y su receta de ramas, y una entrada en `ESPECIES` de `bosque.py`. El visor la toma sola.
