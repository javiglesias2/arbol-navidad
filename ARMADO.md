# Tabla de armado (sirve para cualquier altura)

Contá los segmentos de tronco **desde arriba** (1 = el que lleva la copa). Si tu árbol tiene N segmentos, usá las filas 1 a N.
Cada receta se lee desde el tronco hacia afuera: `E` = rama_ext, `P` = rama_punta, `Y[…]` = rama_y con su brote lateral entre corchetes, `Y'[…]` = rama_y_espejo.
Los zócalos de un segmento suben en espiral; el 1 es el más bajo y el 6 el más alto.

| Seg. | Zócalo 1 | Zócalo 2 | Zócalo 3 | Zócalo 4 | Zócalo 5 | Zócalo 6 |
|---|---|---|---|---|---|---|
| 1 | `P` | `P` | `P` | `P` | `P` | `P` |
| 2 | `E P` | `P` | `P` | `P` | `P` | `E P` |
| 3 | `P` | `E P` | `E P` | `P` | `E P` | `P` |
| 4 | `E P` | `E P` | `E P` | `E P` | `P` | `E P` |
| 5 | `E P` | `E P` | `E P` | `E P` | `E P` | `E P` |
| 6 | `E P` | `E E P` | `E P` | `E P` | `E P` | `E P` |
| 7 | `E E P` | `E P` | `E E P` | `E E P` | `E P` | `E E P` |
| 8 | `E E P` | `E E P` | `E E P` | `E E P` | `E E P` | `E P` |
| 9 | `E E P` | `E E P` | `E E P` | `E E P` | `E E P` | `E E P` |
| 10 | `E Y'[P] E P` | `E E P` | `E E P` | `E E P` | `E E P` | `E Y[P] E P` |
| 11 | `E E P` | `E Y'[P] E P` | `E Y[P] E P` | `E E P` | `E Y[P] E P` | `E E P` |
| 12 | `E Y'[P] E P` | `E Y[P] E P` | `E Y'[P] E P` | `E Y[P] E P` | `E E P` | `E Y[P] E P` |
| 13 | `E Y[P] E P` | `E Y'[P] E P` | `E Y[P] E P` | `E Y'[P] E P` | `E Y[P] E P` | `E Y'[P] E P` |
| 14 | `E Y'[P] E P` | `E Y[E P] E E P` | `E Y'[P] E P` | `E Y[P] E P` | `E Y'[P] E P` | `E Y[P] E P` |
| 15 | `E Y[E P] E E P` | `E Y'[P] E P` | `E Y[E P] E E P` | `E Y'[E P] E E P` | `E Y[P] E P` | `E Y'[E P] E E P` |
| 16 | `E Y'[E P] E E P` | `E Y[E P] E E P` | `E Y'[E P] E E P` | `E Y[E P] E E P` | `E Y'[E P] E E P` | `E Y[P] E P` |
| 17 | `E Y[E P] E E P` | `E Y'[E P] E E P` | `E Y[E P] E E P` | `E Y'[E P] E E P` | `E Y[E P] E E P` | `E Y'[E P] E E P` |
| 18 | `E Y'[E E P] E Y'[P] E P` | `E Y[E P] E E P` | `E Y'[E P] E E P` | `E Y[E P] E E P` | `E Y'[E P] E E P` | `E Y[E E P] E Y[P] E P` |
| 19 | `E Y[E P] E E P` | `E Y'[E E P] E Y'[P] E P` | `E Y[E P] E E P` | `E Y'[E P] E E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E P] E E P` |
| 20 | `E Y'[E E P] E Y'[P] E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[P] E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E P] E E P` | `E Y[E E P] E Y[P] E P` |
| 21 | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[P] E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[P] E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[P] E P` |
| 22 | `E Y'[E E P] E Y'[P] E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[P] E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[P] E P` | `E Y[E E P] E Y[P] E P` |
| 23 | `E Y[E E P] E Y[E P] E E P` | `E Y'[E E P] E Y'[P] E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[E P] E E P` |
| 24 | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[E P] E E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[P] E P` |
| 25 | `E Y[E E P] E Y[E P] E E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[E P] E E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[P] E P` | `E Y'[E E P] E Y'[E P] E E P` |
| 26 | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E P] E E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[E P] E E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[E P] E E P` |
| 27 | `E Y[E E P] E Y[E P] E E P` | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E P] E E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E P] E Y'[E P] E E P` |
| 28 | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E P] E Y'[E P] E E P` | `E Y[E E P] E Y[E E P] E E E P` |
| 29 | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E P] E Y'[E E P] E E E P` |
| 30 | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E E P] E E E P` |
| 31 | `E Y[E E E P] E Y[E E P] E E E E P` | `E Y'[E E P] E Y'[E E P] E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` |
| 32 | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E E P] E Y[E E P] E E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E P] E Y[E E P] E E E P` |
| 33 | `E Y[E E E P] E Y[E E P] E E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E E P] E Y[E E P] E E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E P] E Y[E E P] E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` |
| 34 | `E Y'[E E E E P] E Y'[E E P] E E E E E P` | `E Y[E E E P] E Y[E E P] E E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E E P] E Y[E E P] E E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E E P] E Y[E E P] E E E E P` |
| 35 | `E Y[E E E P] E Y[E E P] E E E E P` | `E Y'[E E E E P] E Y'[E E P] E E E E E P` | `E Y[E E E P] E Y[E E P] E E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E E E P] E Y[E E P] E E E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` |
| 36 | `E Y'[E E E E P] E Y'[E E P] E E E E E P` | `E Y[E E E E P] E Y[E E P] E E E E E P` | `E Y'[E E E E P] E Y'[E E P] E E E E E P` | `E Y[E E E E P] E Y[E E P] E E E E E P` | `E Y'[E E E P] E Y'[E E P] E E E E P` | `E Y[E E E E P] E Y[E E P] E E E E E P` |

# Piezas por altura

| Altura | Troncos | rama_ext | rama_y | rama_y_espejo | rama_punta | Total piezas | Ancho | Filamento |
|---|---|---|---|---|---|---|---|---|
| 16 cm | 0 | 0 | 0 | 0 | 0 | 3 | 14 cm | 0.06 kg |
| 24 cm | 2 | 2 | 0 | 0 | 12 | 19 | 24 cm | 0.12 kg |
| 36 cm | 5 | 16 | 0 | 0 | 30 | 54 | 24 cm | 0.24 kg |
| 44 cm | 7 | 33 | 0 | 0 | 42 | 85 | 34 cm | 0.33 kg |
| 60 cm | 11 | 80 | 3 | 2 | 71 | 170 | 45 cm | 0.57 kg |
| 80 cm | 16 | 160 | 18 | 16 | 130 | 343 | 55 cm | 1.02 kg |
| 100 cm | 21 | 295 | 41 | 38 | 205 | 603 | 66 cm | 1.68 kg |
| 120 cm | 26 | 483 | 71 | 68 | 295 | 946 | 86 cm | 2.53 kg |
| 140 cm | 31 | 749 | 101 | 98 | 385 | 1367 | 96 cm | 3.56 kg |

Siempre se suma 1 base, 1 copa y 1 estrella (ya incluidas en el total).
