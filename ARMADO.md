# Tablas de armado

Generado con `python bosque.py armado`. El [visor](https://javiglesias2.github.io/arbol-navidad/) muestra lo mismo, ya filtrado para la altura que elijas.

**Cómo se leen.** Cada fila es un tramo de tronco con ramas y cada columna, uno de sus zócalos. La receta va desde el tronco hacia afuera, y entre corchetes está lo que se encastra en las salidas laterales. Las filas se cuentan **desde arriba** (1 = el tramo que lleva la copa), así que la misma tabla sirve para cualquier altura: la segunda tabla de cada especie dice qué filas usa cada tamaño.

## Abeto (*Abies*)

`E` = rama_ext, `Y` = rama_y, `Y'` = rama_y_espejo, `P` = rama_punta.

| Fila | Zócalo 1 | Zócalo 2 | Zócalo 3 | Zócalo 4 | Zócalo 5 | Zócalo 6 |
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

| Altura | Ancho | Filas, de arriba hacia abajo | tronco | rama_ext | rama_y | rama_y_espejo | rama_punta | Total | Filamento |
|---|---|---|---|---|---|---|---|---|---|
| 16 cm | 14 cm | – | 0 | 0 | 0 | 0 | 0 | 3 | 0,06 kg |
| 20 cm | 14 cm | 1 | 1 | 0 | 0 | 0 | 6 | 10 | 0,09 kg |
| 24 cm | 24 cm | 1, 2 | 2 | 2 | 0 | 0 | 12 | 19 | 0,12 kg |
| 28 cm | 24 cm | 1 a 3 | 3 | 5 | 0 | 0 | 18 | 29 | 0,16 kg |
| 32 cm | 24 cm | 1 a 4 | 4 | 10 | 0 | 0 | 24 | 41 | 0,20 kg |
| 36 cm | 24 cm | 1 a 5 | 5 | 16 | 0 | 0 | 30 | 54 | 0,24 kg |
| 40 cm | 34 cm | 1 a 6 | 6 | 23 | 0 | 0 | 36 | 68 | 0,28 kg |
| 44 cm | 34 cm | 1 a 7 | 7 | 33 | 0 | 0 | 42 | 85 | 0,33 kg |
| 48 cm | 34 cm | 1 a 8 | 8 | 44 | 0 | 0 | 48 | 103 | 0,39 kg |
| 52 cm | 34 cm | 1 a 9 | 9 | 56 | 0 | 0 | 54 | 122 | 0,44 kg |
| 56 cm | 45 cm | 1 a 10 | 10 | 68 | 1 | 1 | 62 | 145 | 0,51 kg |
| 60 cm | 45 cm | 1 a 11 | 11 | 80 | 3 | 2 | 71 | 170 | 0,58 kg |
| 64 cm | 45 cm | 1 a 12 | 12 | 92 | 6 | 4 | 82 | 199 | 0,66 kg |
| 68 cm | 45 cm | 1 a 13 | 13 | 104 | 9 | 7 | 94 | 230 | 0,74 kg |
| 72 cm | 55 cm | 1 a 14 | 14 | 118 | 12 | 10 | 106 | 263 | 0,83 kg |
| 76 cm | 55 cm | 1 a 15 | 15 | 138 | 15 | 13 | 118 | 302 | 0,93 kg |
| 80 cm | 55 cm | 1 a 16 | 16 | 160 | 18 | 16 | 130 | 343 | 1,04 kg |
| 84 cm | 55 cm | 1 a 17 | 17 | 184 | 21 | 19 | 142 | 386 | 1,15 kg |
| 88 cm | 66 cm | 1 a 18 | 18 | 210 | 25 | 23 | 156 | 435 | 1,28 kg |
| 92 cm | 66 cm | 1 a 19 | 19 | 236 | 29 | 27 | 170 | 484 | 1,40 kg |
| 96 cm | 66 cm | 1 a 20 | 20 | 265 | 35 | 32 | 187 | 542 | 1,55 kg |
| 100 cm | 66 cm | 1 a 21 | 21 | 295 | 41 | 38 | 205 | 603 | 1,70 kg |
| 104 cm | 66 cm | 1 a 22 | 22 | 325 | 47 | 44 | 223 | 664 | 1,86 kg |
| 108 cm | 76 cm | 1 a 23 | 23 | 361 | 53 | 50 | 241 | 731 | 2,02 kg |
| 112 cm | 76 cm | 1 a 24 | 24 | 399 | 59 | 56 | 259 | 800 | 2,20 kg |
| 116 cm | 76 cm | 1 a 25 | 25 | 439 | 65 | 62 | 277 | 871 | 2,38 kg |
| 120 cm | 86 cm | 1 a 26 | 26 | 483 | 71 | 68 | 295 | 946 | 2,56 kg |
| 124 cm | 86 cm | 1 a 27 | 27 | 529 | 77 | 74 | 313 | 1023 | 2,76 kg |
| 128 cm | 86 cm | 1 a 28 | 28 | 581 | 83 | 80 | 331 | 1106 | 2,96 kg |
| 132 cm | 86 cm | 1 a 29 | 29 | 635 | 89 | 86 | 349 | 1191 | 3,18 kg |
| 136 cm | 86 cm | 1 a 30 | 30 | 689 | 95 | 92 | 367 | 1276 | 3,39 kg |
| 140 cm | 96 cm | 1 a 31 | 31 | 749 | 101 | 98 | 385 | 1367 | 3,62 kg |
| 144 cm | 96 cm | 1 a 32 | 32 | 811 | 107 | 104 | 403 | 1460 | 3,85 kg |
| 148 cm | 96 cm | 1 a 33 | 33 | 875 | 113 | 110 | 421 | 1555 | 4,08 kg |

El total ya incluye 1 base, 1 copa y 1 estrella.

## Pehuén adulto (*Araucaria araucana*)

`E` = pehuen_rama, `H` = pehuen_horqueta, `P` = pehuen_punta, `N` = pehuen_pina.

| Fila | Zócalo 1 | Zócalo 2 | Zócalo 3 | Zócalo 4 | Zócalo 5 |
|---|---|---|---|---|---|
| 1 | `H[P · P] P` | `H[P · P] P` | `H[P · P] P` | `H[P · P] P` | `H[P · P] P` |
| 2 | `H[E P · E P] H[P · P] P` | `H[P · P] P` | `H[P · P] P` | `H[P · P] P` | `H[P · P] P` |
| 3 | `H[E P · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` | `H[N · E P] H[P · P] P` |
| 4 | `H[E P · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` | `H[N · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` |
| 5 | `E H[N · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `H[E P · E P] H[P · P] P` |
| 6 | `E H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[N · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` |
| 7 | `E H[E P · E P] H[P · P] P` | `E H[N · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` |
| 8 | `E H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[N · E P] H[P · P] P` |
| 9 | `E H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` |
| 10 | `E H[N · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` |
| 11 | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` |
| 12 | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` |
| 13 | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[P · P] P` |
| 14 | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` |
| 15 | `E H[N · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` |
| 16 | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` |
| 17 | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` |
| 18 | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[E P · E P] H[P · P] P` |
| 19 | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[N · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[P · P] P` | `E H[E E P · E E P] H[E P · E P] H[E P · E P] H[E P · E P] H[P · P] P` |

| Altura | Ancho | Filas, de arriba hacia abajo | pehuen_tronco | pehuen_verticilo | pehuen_rama | pehuen_horqueta | pehuen_punta | pehuen_pina | Total | Filamento |
|---|---|---|---|---|---|---|---|---|---|---|
| 12 cm | 14 cm | – | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0,08 kg |
| 16 cm | 14 cm | – | 1 | 0 | 0 | 0 | 0 | 0 | 4 | 0,09 kg |
| 18 cm | 21 cm | 1 | 1 | 1 | 0 | 5 | 15 | 0 | 25 | 0,15 kg |
| 21 cm | 29 cm | 1, 2 | 1 | 2 | 2 | 11 | 32 | 0 | 51 | 0,22 kg |
| 27 cm | 29 cm | 1 a 3 | 2 | 3 | 11 | 21 | 56 | 1 | 97 | 0,35 kg |
| 31 cm | 29 cm | 1 a 3 | 3 | 3 | 11 | 21 | 56 | 1 | 98 | 0,37 kg |
| 34 cm | 29 cm | 1 a 4 | 3 | 4 | 20 | 31 | 80 | 2 | 143 | 0,48 kg |
| 38 cm | 29 cm | 1 a 4 | 4 | 4 | 20 | 31 | 80 | 2 | 144 | 0,50 kg |
| 40 cm | 37 cm | 1 a 5 | 4 | 5 | 31 | 41 | 104 | 3 | 191 | 0,62 kg |
| 44 cm | 37 cm | 1 a 5 | 5 | 5 | 31 | 41 | 104 | 3 | 192 | 0,63 kg |
| 47 cm | 37 cm | 1 a 6 | 5 | 6 | 45 | 51 | 128 | 4 | 242 | 0,76 kg |
| 51 cm | 37 cm | 1 a 6 | 6 | 6 | 45 | 51 | 128 | 4 | 243 | 0,78 kg |
| 53 cm | 37 cm | 1 a 7 | 6 | 7 | 59 | 61 | 152 | 5 | 293 | 0,90 kg |
| 56 cm | 44 cm | 1 a 8 | 6 | 8 | 77 | 72 | 178 | 6 | 350 | 1,04 kg |
| 57 cm | 37 cm | 1 a 7 | 7 | 7 | 59 | 61 | 152 | 5 | 294 | 0,92 kg |
| 60 cm | 44 cm | 1 a 8 | 7 | 8 | 77 | 72 | 178 | 6 | 351 | 1,06 kg |
| 62 cm | 44 cm | 1 a 9 | 7 | 9 | 98 | 84 | 206 | 7 | 414 | 1,22 kg |
| 66 cm | 44 cm | 1 a 9 | 8 | 9 | 98 | 84 | 206 | 7 | 415 | 1,23 kg |
| 69 cm | 44 cm | 1 a 10 | 8 | 10 | 127 | 98 | 238 | 8 | 492 | 1,42 kg |
| 73 cm | 44 cm | 1 a 10 | 9 | 10 | 127 | 98 | 238 | 8 | 493 | 1,43 kg |
| 75 cm | 44 cm | 1 a 11 | 9 | 11 | 160 | 113 | 272 | 9 | 577 | 1,64 kg |
| 79 cm | 44 cm | 1 a 11 | 10 | 11 | 160 | 113 | 272 | 9 | 578 | 1,65 kg |
| 82 cm | 44 cm | 1 a 12 | 10 | 12 | 193 | 128 | 306 | 10 | 662 | 1,85 kg |
| 84 cm | 51 cm | 1 a 13 | 10 | 13 | 230 | 145 | 344 | 11 | 756 | 2,08 kg |
| 86 cm | 44 cm | 1 a 12 | 11 | 12 | 193 | 128 | 306 | 10 | 663 | 1,87 kg |
| 88 cm | 51 cm | 1 a 13 | 11 | 13 | 230 | 145 | 344 | 11 | 757 | 2,09 kg |
| 91 cm | 51 cm | 1 a 14 | 11 | 14 | 269 | 163 | 384 | 12 | 856 | 2,33 kg |
| 95 cm | 51 cm | 1 a 14 | 12 | 14 | 269 | 163 | 384 | 12 | 857 | 2,35 kg |
| 97 cm | 51 cm | 1 a 15 | 12 | 15 | 312 | 183 | 428 | 13 | 966 | 2,60 kg |
| 101 cm | 51 cm | 1 a 15 | 13 | 15 | 312 | 183 | 428 | 13 | 967 | 2,62 kg |
| 104 cm | 51 cm | 1 a 16 | 13 | 16 | 355 | 203 | 472 | 14 | 1076 | 2,88 kg |
| 108 cm | 51 cm | 1 a 16 | 14 | 16 | 355 | 203 | 472 | 14 | 1077 | 2,89 kg |
| 110 cm | 51 cm | 1 a 17 | 14 | 17 | 398 | 223 | 516 | 15 | 1186 | 3,15 kg |
| 113 cm | 57 cm | 1 a 18 | 14 | 18 | 443 | 244 | 562 | 16 | 1300 | 3,43 kg |
| 114 cm | 51 cm | 1 a 17 | 15 | 17 | 398 | 223 | 516 | 15 | 1187 | 3,17 kg |
| 117 cm | 57 cm | 1 a 18 | 15 | 18 | 443 | 244 | 562 | 16 | 1301 | 3,44 kg |
| 119 cm | 57 cm | 1 a 19 | 15 | 19 | 490 | 266 | 610 | 17 | 1420 | 3,72 kg |
| 123 cm | 57 cm | 1 a 19 | 16 | 19 | 490 | 266 | 610 | 17 | 1421 | 3,74 kg |

El total ya incluye 1 base, 1 pehuen_copa y 1 estrella.

## Pehuén joven (*Araucaria araucana*)

`B` = pehuen_joven_rama, `H` = pehuen_horqueta, `C` = pehuen_joven_punta.

**Ojo:** Las puntas curvas van con la curva hacia arriba; los tramos y las horquetas, con la cara plana hacia abajo.

| Fila | Zócalo 1 | Zócalo 2 | Zócalo 3 | Zócalo 4 | Zócalo 5 |
|---|---|---|---|---|---|
| 1 | `C` | `C` | `C` | `C` | `C` |
| 2 | `H[C · C] C` | `C` | `C` | `H[C · C] C` | `C` |
| 3 | `H[C · C] C` | `H[C · C] C` | `H[C · C] C` | `H[C · C] C` | `H[C · C] C` |
| 4 | `H[C · C] C` | `H[C · C] C` | `H[C · C] C` | `H[C · C] C` | `H[C · C] C` |
| 5 | `B H[C · C] C` | `B H[C · C] C` | `H[C · C] C` | `B H[C · C] C` | `H[C · C] C` |
| 6 | `B H[C · C] C` | `B H[C · C] C` | `B H[C · C] C` | `B H[C · C] C` | `B H[C · C] C` |
| 7 | `B H[C · C] C` | `B H[C · C] C` | `B H[C · C] C` | `B H[C · C] C` | `B H[C · C] C` |
| 8 | `B H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] C` |
| 9 | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` |
| 10 | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` |
| 11 | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[C · C] H[C · C] C` |
| 12 | `B H[B C · B C] B H[C · C] C` | `B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[C · C] H[C · C] C` |
| 13 | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` |
| 14 | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` |
| 15 | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] C` |
| 16 | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` |
| 17 | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` |
| 18 | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` |
| 19 | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[C · C] H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` |
| 20 | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` |
| 21 | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` |
| 22 | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` |
| 23 | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` |
| 24 | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` |
| 25 | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` | `B H[B C · B C] B H[B C · B C] B H[C · C] C` |

| Altura | Ancho | Filas, de arriba hacia abajo | pehuen_joven_tronco | pehuen_joven_rama | pehuen_horqueta | pehuen_joven_punta | Total | Filamento |
|---|---|---|---|---|---|---|---|---|
| 16 cm | 14 cm | – | 0 | 0 | 0 | 0 | 3 | 0,08 kg |
| 21 cm | 14 cm | 1 | 1 | 0 | 0 | 5 | 9 | 0,12 kg |
| 26 cm | 19 cm | 1, 2 | 2 | 0 | 2 | 14 | 21 | 0,17 kg |
| 31 cm | 19 cm | 1 a 3 | 3 | 0 | 7 | 29 | 42 | 0,26 kg |
| 36 cm | 19 cm | 1 a 4 | 4 | 0 | 12 | 44 | 63 | 0,34 kg |
| 41 cm | 28 cm | 1 a 5 | 5 | 3 | 17 | 59 | 87 | 0,43 kg |
| 46 cm | 28 cm | 1 a 6 | 6 | 8 | 22 | 74 | 113 | 0,52 kg |
| 51 cm | 28 cm | 1 a 7 | 7 | 13 | 27 | 89 | 139 | 0,61 kg |
| 56 cm | 36 cm | 1 a 8 | 8 | 18 | 34 | 108 | 171 | 0,72 kg |
| 61 cm | 36 cm | 1 a 9 | 9 | 23 | 44 | 133 | 212 | 0,86 kg |
| 66 cm | 36 cm | 1 a 10 | 10 | 28 | 54 | 158 | 253 | 1,00 kg |
| 71 cm | 36 cm | 1 a 11 | 11 | 33 | 64 | 183 | 294 | 1,14 kg |
| 76 cm | 45 cm | 1 a 12 | 12 | 47 | 74 | 208 | 344 | 1,29 kg |
| 81 cm | 45 cm | 1 a 13 | 13 | 67 | 84 | 233 | 400 | 1,46 kg |
| 86 cm | 45 cm | 1 a 14 | 14 | 87 | 94 | 258 | 456 | 1,63 kg |
| 91 cm | 53 cm | 1 a 15 | 15 | 107 | 106 | 287 | 518 | 1,82 kg |
| 96 cm | 53 cm | 1 a 16 | 16 | 127 | 121 | 322 | 589 | 2,03 kg |
| 101 cm | 53 cm | 1 a 17 | 17 | 147 | 136 | 357 | 660 | 2,25 kg |
| 106 cm | 53 cm | 1 a 18 | 18 | 167 | 151 | 392 | 731 | 2,46 kg |
| 111 cm | 62 cm | 1 a 19 | 19 | 193 | 166 | 427 | 808 | 2,69 kg |
| 116 cm | 62 cm | 1 a 20 | 20 | 228 | 181 | 462 | 894 | 2,93 kg |
| 121 cm | 62 cm | 1 a 21 | 21 | 263 | 196 | 497 | 980 | 3,18 kg |
| 126 cm | 62 cm | 1 a 22 | 22 | 298 | 211 | 532 | 1066 | 3,43 kg |
| 131 cm | 62 cm | 1 a 23 | 23 | 333 | 226 | 567 | 1152 | 3,67 kg |
| 136 cm | 62 cm | 1 a 24 | 24 | 368 | 241 | 602 | 1238 | 3,92 kg |
| 141 cm | 62 cm | 1 a 25 | 25 | 403 | 256 | 637 | 1324 | 4,17 kg |

El total ya incluye 1 base, 1 pehuen_joven_copa y 1 estrella.

## Raulí (*Nothofagus alpina*)

`E` = rauli_rama, `Y` = rauli_rama_y, `Y'` = rauli_rama_y_espejo, `P` = rauli_punta.

| Fila | Zócalo 1 | Zócalo 2 | Zócalo 3 | Zócalo 4 | Zócalo 5 | Zócalo 6 |
|---|---|---|---|---|---|---|
| 1 | `Y'[P] P` | `Y[P] P` | `Y'[P] P` | `Y[P] P` | `Y'[P] P` | `Y[P] P` |
| 2 | `Y[E P] Y'[P] P` | `Y'[E P] Y[P] P` | `Y[P] P` | `Y'[E P] Y[P] P` | `Y[P] P` | `Y'[E P] Y[P] P` |
| 3 | `Y'[E P] Y[P] P` | `Y[E P] Y'[P] P` | `Y'[E P] Y[P] P` | `Y[E P] Y'[P] P` | `Y'[E P] Y[P] P` | `Y[E P] Y'[P] P` |
| 4 | `E Y'[E P] Y[P] P` | `Y'[E P] Y[P] P` | `E Y'[E P] Y[P] P` | `Y'[E P] Y[P] P` | `Y[E P] Y'[P] P` | `Y'[E P] Y[P] P` |
| 5 | `E Y[E P] Y'[P] P` | `E Y'[E P] Y[P] P` | `E Y[E P] Y'[P] P` | `E Y'[E P] Y[P] P` | `E Y[E P] Y'[P] P` | `Y[E P] Y'[P] P` |
| 6 | `E Y'[E P] Y[P] P` | `E Y[E P] Y'[P] P` | `E Y'[E P] Y[P] P` | `E Y[E P] Y'[P] P` | `E Y'[E P] Y[P] P` | `E Y[E P] Y'[P] P` |
| 7 | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E P] Y[P] P` | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E P] Y[P] P` | `E Y[E P] Y'[P] P` | `E Y'[E P] Y[P] P` |
| 8 | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E P] Y'[P] P` |
| 9 | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` |
| 10 | `E Y'[E E P] Y[E E P] Y'[E P] Y[P] P` | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E E P] Y'[E P] Y[P] P` |
| 11 | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E E P] Y'[E P] Y[P] P` | `E Y[E E P] Y'[E P] Y[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E E P] Y'[E E P] Y[E P] Y'[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` |
| 12 | `E Y'[E E P] Y[E E P] Y'[E P] Y[P] P` | `E Y[E E P] Y'[E E P] Y[E P] Y'[P] P` | `E Y'[E E P] Y[E E P] Y'[E P] Y[P] P` | `E Y[E E P] Y'[E E P] Y[E P] Y'[P] P` | `E Y'[E E P] Y[E P] Y'[P] P` | `E Y[E E P] Y'[E E P] Y[E P] Y'[P] P` |

| Altura | Ancho | Filas, de arriba hacia abajo | tronco_liso | tronco | rauli_rama | rauli_rama_y | rauli_rama_y_espejo | rauli_punta | Total | Filamento |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 cm | 14 cm | – | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0,07 kg |
| 19 cm | 14 cm | – | 1 | 0 | 0 | 0 | 0 | 0 | 4 | 0,08 kg |
| 23 cm | 22 cm | 1 | 1 | 1 | 0 | 3 | 3 | 12 | 23 | 0,14 kg |
| 27 cm | 31 cm | 1, 2 | 1 | 2 | 4 | 9 | 7 | 28 | 54 | 0,23 kg |
| 35 cm | 31 cm | 1, 2, 1 | 2 | 3 | 4 | 12 | 10 | 40 | 74 | 0,30 kg |
| 39 cm | 31 cm | 1 a 3, 2 | 2 | 4 | 14 | 21 | 17 | 62 | 123 | 0,43 kg |
| 43 cm | 31 cm | 1 a 3, 2, 1 | 2 | 5 | 14 | 24 | 20 | 74 | 142 | 0,48 kg |
| 51 cm | 39 cm | 1 a 4, 3, 2 | 3 | 6 | 28 | 33 | 29 | 98 | 200 | 0,65 kg |
| 59 cm | 39 cm | 1 a 5, 4, 3 | 4 | 7 | 43 | 39 | 37 | 118 | 251 | 0,80 kg |
| 63 cm | 39 cm | 1 a 5, 4, 3, 2 | 4 | 8 | 47 | 45 | 41 | 134 | 282 | 0,88 kg |
| 67 cm | 39 cm | 1 a 6, 5, 4, 3 | 4 | 9 | 66 | 51 | 49 | 154 | 336 | 1,03 kg |
| 75 cm | 39 cm | 1 a 6, 5, 4, 3, 2 | 5 | 10 | 70 | 57 | 53 | 170 | 368 | 1,13 kg |
| 83 cm | 46 cm | 1 a 7, 6, 5, 4, 3 | 6 | 11 | 94 | 65 | 61 | 192 | 432 | 1,31 kg |
| 87 cm | 46 cm | 1 a 8, 7, 6, 5, 4 | 6 | 12 | 126 | 75 | 70 | 217 | 509 | 1,51 kg |
| 91 cm | 46 cm | 1 a 8, 7, 6, 5, 4, 3 | 6 | 13 | 132 | 81 | 76 | 235 | 546 | 1,61 kg |
| 99 cm | 46 cm | 1 a 9, 8, 7, 6, 5, 4 | 7 | 14 | 172 | 92 | 88 | 264 | 640 | 1,87 kg |
| 107 cm | 46 cm | 1 a 9, 8, 7, 6, 5, 4, 3 | 8 | 15 | 178 | 98 | 94 | 282 | 678 | 1,99 kg |
| 111 cm | 53 cm | 1 a 10, 9, 8, 7, 6, 5, 4 | 8 | 16 | 222 | 111 | 106 | 313 | 779 | 2,25 kg |
| 115 cm | 53 cm | 1 a 11, 10, 9, 8, 7, 6, 5 | 8 | 17 | 268 | 125 | 119 | 346 | 886 | 2,53 kg |
| 123 cm | 53 cm | 1 a 11, 10, 9, 8, 7, 6, 5, 4 | 9 | 18 | 276 | 131 | 125 | 364 | 926 | 2,65 kg |
| 131 cm | 53 cm | 1 a 12, 11, 10, 9, 8, 7, 6, 5 | 10 | 19 | 330 | 146 | 141 | 401 | 1050 | 2,98 kg |
| 135 cm | 53 cm | 1 a 12, 11, 10, 9, 8, 7, 6, 5, 4 | 10 | 20 | 338 | 152 | 147 | 419 | 1089 | 3,09 kg |

El total ya incluye 1 base, 1 rauli_copa y 1 estrella.
