# Abeto modular para imprimir en FDM

Árbol de Navidad que imita un abeto real. Se imprime con **7 piezas distintas** (más el espejo de una de ellas) y crece **agregando piezas**: el mismo juego arma un árbol desde 16 cm (base + copa + estrella) hasta más de 1,4 m.

- **Visor 3D en línea:** https://javiglesias2.github.io/arbol-navidad/
- Para verlo en tu PC, usá un servidor local (`python3 -m http.server` en esta carpeta y entrá a `/visor/`).
- Los STL listos para imprimir están en `stl/`.
- La tabla de armado y la cantidad de piezas por altura están en [ARMADO.md](ARMADO.md).

## Las piezas

| Archivo | Qué es | Cómo se imprime | Medida |
|---|---|---|---|
| `tronco.stl` | Segmento de tronco de 40 mm con 6 zócalos en espiral | parado, sin soportes | 39 × 37 × 49 mm |
| `rama_ext.stl` | Tramo de rama: enchufe atrás, zócalo adelante | acostado, plano | 73 × 40 × 5 mm |
| `rama_y.stl` | Tramo con brote lateral (bifurcación) | acostado, plano | 74 × 40 × 7 mm |
| `rama_y_espejo.stl` | La misma bifurcación espejada (brote al otro lado) | acostado, plano | 74 × 40 × 7 mm |
| `rama_punta.stl` | Punta de rama: cierra cada rama | acostado, plano | 62 × 36 × 3 mm |
| `copa.stl` | Punta del árbol: guía central con ramitas hacia arriba | parada, sin soportes | 64 × 60 × 103 mm |
| `base.stl` | Tocón con 5 raíces, con agujeros para tornillos | acostada, plana | 124 × 127 × 31 mm |
| `estrella.stl` | Estrella con espiga (opcional) | acostada, plana | 42 × 48 × 6 mm |

### Cómo logra parecer un árbol real

- Cada rama es un ramillete de abeto: eje central, ramitas laterales en pares y agujas individuales, con el espesor bajando del eje (2,8 mm) a las agujas (1 mm).
- Las ramas salen del tronco hacia arriba (20°) y cada tramo que se agrega baja 5°, así las ramas largas de abajo se arquean como en un abeto de verdad.
- Los 6 zócalos de cada segmento siguen el ángulo áureo (137,5°) y el encastre en "D" gira cada segmento 105°, así la espiral sigue sin cortes entre segmentos y no hay columnas de ramas alineadas.
- Las ramas se bifurcan a medida que se alargan, para que la parte baja quede tupida.

## Impresión

- **Material**: PLA para árboles chicos. De 80 cm para arriba conviene **PETG** en las ramas: el PLA se deforma con el tiempo bajo carga y con calor, y las ramas largas pasan semanas en voladizo. Verde para ramas y copa; marrón para tronco y base; dorado para la estrella.
- **Boquilla 0,4 mm, capa 0,2 mm** (0,15 mm da agujas más prolijas). Las agujas miden 0,9 → 0,45 mm de ancho: usá el generador de perímetros *Arachne* (PrusaSlicer/OrcaSlicer/Cura, viene por defecto) para que no desaparezcan.
- **Relleno**: el que venga; las ramas son tan finas que salen casi enteras con perímetros. Tronco y base: 20–30 %.
- **Sin soportes** en ninguna pieza. Lo único que queda en el aire son los techos de los zócalos de las ramas planas, puentes de 4,8 mm. En el tronco y en la copa todo voladizo queda en 45° o menos (el zócalo del tronco tiene techo a dos aguas).
- Las piezas planas entran muchas por cama: en una de 220 × 220 mm caben unas 12–15.

### Ajuste de los encastres

Todos los encastres de rama son el mismo enchufe octogonal de 6 × 2,6 mm con **0,15 mm de holgura por lado**. Antes de imprimir en serie, probá **un tronco + una rama_ext + una rama_punta**:

- Si entra duro, subí `CL` a 0,2 en `arbol.py` y regenerá.
- Si queda flojo, bajá a 0,1, o poné una gota de pegamento.

El encastre tronco-tronco (la "D") usa `CL_T = 0,2` mm radial.

## Armado

1. Encastrá el primer tronco en la base. La "D" deja una sola posición.
2. Apilá los troncos que necesites (en [ARMADO.md](ARMADO.md) figura cuántos según la altura).
3. Armá cada rama según la tabla de armado y enchufala hasta el tope en su zócalo. La tabla cuenta los segmentos **desde arriba**, así que la misma tabla sirve para cualquier altura: un árbol más grande solo agrega filas abajo.
4. Poné la copa en el último tronco y la estrella en la copa (la espiga es cuadrada: elegí hacia dónde mira).
5. **De 60 cm para arriba**: pasá una varilla de 8 mm (de madera o roscada M8) por el agujero central de base, troncos y copa (entra 26 mm en la copa), y atornillá la base a una tabla o a un pie más grande con 5 tornillos de 4 mm. La base sola es estable hasta unos 50–60 cm.

## Escala y límites

- Con escala 100 %, lo más chico es copa + base + estrella (16 cm), y con 1 segmento llega a 20 cm.
- Para un árbol más chico se puede imprimir todo el juego a menor escala desde el laminador, pero las holguras también se achican. Para eso conviene editar `CL` dividiéndolo por la escala y regenerar. Por debajo del 75 % las agujas quedan más finas de lo que imprime bien una boquilla de 0,4 mm.
- Por encima de 1 m la cantidad de piezas crece rápido (ver tabla en ARMADO.md): 600 piezas para 1 m y casi 1400 para 1,4 m. Otra opción es imprimir todo al 130–150 % (con `CL` corregido) y armar un árbol del tamaño de uno de 1 m pero más alto.

## Regenerar o modificar

Todo sale de `arbol.py` (Python 3 + `manifold3d`, `numpy`, `trimesh`):

```bash
python3 -m venv .venv && .venv/bin/pip install numpy manifold3d trimesh
```

```bash
.venv/bin/python arbol.py stl
```

```bash
.venv/bin/python arbol.py check
```

```bash
.venv/bin/python arbol.py layout 600 1000
```

- `stl`: genera `stl/*.stl`.
- `check`: controla que las piezas encastradas no choquen entre sí y que el enchufe entre en el zócalo.
- `overhang`: informa los voladizos de más de 45° de cada pieza.
- `tabla` / `layout`: tabla de armado y piezas por altura.
- `visor`: regenera las mallas livianas del visor web.

Los parámetros (holguras, inclinación, caída por tramo, largo de los tramos, alto del segmento) están al principio de `arbol.py`.
