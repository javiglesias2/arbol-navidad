"""
Raulí (Nothofagus alpina), el árbol de la cuenca del lago Lácar, con los encastres del abeto.

Rasgos que imita: tronco recto con la parte baja desnuda, copa ovalada con ramas que suben, y
hojas anchas con las nervaduras marcadas, que en otoño pasan del verde al rojo.

Piezas propias:
  tronco_liso         tramo de tronco sin zócalos, 40 mm
  rauli_rama          tramo de rama (se encadena)
  rauli_rama_y        tramo con brote lateral; rauli_rama_y_espejo es la misma pieza espejada
  rauli_punta         punta de rama
  rauli_copa          remate del árbol, se imprime parado
Comparte con el abeto: base, tronco y estrella.
"""
import math

import numpy as np
from manifold3d import CrossSection, Manifold

import arbol as A
from arbol import MIRROR_Y, P, Ry, Rz, T, apply, rot2, union

Q = dict(
    PITCH=50.0,     # largo útil de los tramos
    RISE=5.0,       # cada tramo encadenado sube la rama estos grados
    FLOOR=1.7,      # piso bajo el zócalo en su boca
    LEAF_L=11.5,    # largo de hoja
    LEAF_W=6.4,     # ancho de hoja
    LEAF_H=0.8,     # espesor de la lámina
    VEIN_H=0.5,     # relieve de las nervaduras
    TWIG_L=25.0,    # largo de las ramitas
    TWIG_ANG=50.0,
    SIDE_X=13.5,
    SIDE_ANG=46.0,
    SIDE_D=19.0,
    COPA_H=88.0,
)


# ----------------------------------------------------------------------------
# hojas
# ----------------------------------------------------------------------------
def leaf(p, d, L=None, W=None, ang0=0.0, wedge=False):
    """Hoja oval apoyada en la cama, con pecíolo, nervio central y nervaduras en relieve."""
    L = L or Q["LEAF_L"]; W = W or Q["LEAF_W"]
    d = np.asarray(d, float) / np.linalg.norm(d)
    d = rot2(d, ang0)
    n = np.array([-d[1], d[0]])
    p = np.asarray(p, float)
    at = lambda u, v: p + d * (u * L) + n * (v * W / 2)
    us = np.linspace(0.12, 1.0, 13)
    prof = [min(1.0, 1.25 * math.sin(math.pi * ((u - 0.12) / 0.88) ** 0.80) ** 0.75) for u in us[:-1]] + [0.0]
    if wedge:       # base en cuña, para las hojas que se imprimen paradas
        prof = [min(w, 0.10 + 1.75 * (u - 0.12)) for u, w in zip(us, prof)]
    prof[0] = 0.12
    # borde apenas ondulado, como el de la hoja real
    prof = [w * (1 + (0.045 if i % 2 else -0.045)) for i, w in enumerate(prof)]
    ring = [at(u, w) for u, w in zip(us, prof)] + [at(u, -w) for u, w in list(zip(us, prof))[-2::-1]]
    cs = CrossSection([[tuple(q) for q in ring]])
    if cs.area() < 1e-6:
        cs = CrossSection([[tuple(q) for q in ring[::-1]]])
    H, V = Q["LEAF_H"], Q["VEIN_H"]
    parts = [cs.extrude(H), A.prism_seg(p, at(0.9, 0), 0.62, 0.36, H + V + 0.15, H + 0.3, 6)]
    for u in (0.26, 0.43, 0.60):
        w = float(np.interp(u + 0.17, us, prof))
        for s in (-1, 1):
            parts.append(A.prism_seg(at(u, 0), at(u + 0.17, s * (w - 0.17)), 0.30, 0.24, H + V, H + V * 0.7, 6))
    return parts


def twig(p, axis, side, ang, L, rng, first=6.0, step=4.4, leaf_ang=46.0, bend=10.0, k=1.0, out_ang=None):
    """Ramita con hojas alternas y una terminal."""
    d = rot2(axis, side * ang)
    pts = [np.array(p, float)]
    m = 3
    for i in range(m):
        d = rot2(d, -side * bend / m)
        pts.append(pts[-1] + d * L / m)
    parts = [A.prism_seg(pts[i], pts[i + 1], 1.15 - 0.15 * i, 1.0 - 0.15 * i, 2.3 - 0.25 * i, 2.05 - 0.25 * i, 8)
             for i in range(m)]
    x, sd = first, side
    while x < L - 1.5:
        q, dd = A.polyline_at(pts, x)
        f = x / L
        parts += leaf(q, dd, Q["LEAF_L"] * k * (1 - 0.15 * f) * rng.uniform(.95, 1.05), Q["LEAF_W"] * k * (1 - 0.1 * f),
                      sd * ((out_ang if out_ang and sd == side else leaf_ang) - 6 * f), wedge=bool(out_ang))
        x += step * k; sd = -sd
    q, dd = pts[-1], (pts[-1] - pts[-2]) / np.linalg.norm(pts[-1] - pts[-2])
    parts += leaf(q - dd * 0.5, dd, Q["LEAF_L"] * k, Q["LEAF_W"] * k, wedge=bool(out_ang))
    return parts


# ----------------------------------------------------------------------------
# ramas (se imprimen acostadas)
# ----------------------------------------------------------------------------
def child_main():
    return T(Q["PITCH"], 0, Q["FLOOR"]) @ Ry(-Q["RISE"])


def child_side():
    a = math.radians(Q["SIDE_ANG"])
    return T(Q["SIDE_X"] + Q["SIDE_D"] * math.cos(a), Q["SIDE_D"] * math.sin(a), Q["FLOOR"]) @ \
        Rz(Q["SIDE_ANG"]) @ Ry(-Q["RISE"])


def make_rama(fork=False):
    rng = np.random.RandomState(31 if fork else 30)
    L = Q["PITCH"]
    X = np.array([1.0, 0.0])
    parts = [A.plug(), A.heel(), A.prism_seg((2.0, 0), (L - 10.0, 0), 2.6, 2.3, 2.8, 2.8, 12), A.node_block(child_main())]
    frames = [child_main()]
    # ramitas alternas, parejas entre una pieza y la siguiente
    for i, x in enumerate((3.0, 15.5, 28.0, 40.0)):
        side = 1 if i % 2 == 0 else -1
        if fork and side == 1:
            continue        # de ese lado va el brote
        parts += twig((x, 0.0), X, side, Q["TWIG_ANG"], Q["TWIG_L"] * rng.uniform(.94, 1.03), rng)
    if fork:
        f = child_side()
        frames.append(f)
        a = math.radians(Q["SIDE_ANG"])
        u = np.array([math.cos(a), math.sin(a)])
        j = np.array([Q["SIDE_X"], 0.0])
        parts.append(A.prism_seg(j - X * 2.0, j + u * (Q["SIDE_D"] - P["PL"] - 1.0), 3.0, 2.8, 3.2, 3.8, 12))
        parts.append(A.node_block(f, back=P["PL"] + 5.0))
        parts += leaf((5.0, 1.5), rot2(X, 78), 10.5, 6.0)
    # hojas sueltas sobre el eje, donde queda lugar
    parts += leaf((9.0, 1.5 if not fork else -1.5), rot2(X, 62 if not fork else -62), 8.0, 5.0) if not fork else []
    body = union(parts)
    return body - union([apply(A.socket_cutter(), f) for f in frames])


def make_punta():
    rng = np.random.RandomState(33)
    X = np.array([1.0, 0.0])
    L = 40.0
    parts = [A.plug(), A.heel(), A.prism_seg((2.0, 0), (L * .55, 0), 2.6, 1.8, 2.8, 2.6, 12),
             A.prism_seg((L * .55, 0), (L, 0), 1.8, 1.0, 2.6, 1.9, 12)]
    for i, (x, tl) in enumerate(((3.0, 24.0), (13.0, 22.0), (22.5, 16.5), (30.5, 11.5))):
        side = 1 if i % 2 == 0 else -1
        parts += twig((x, 0.0), X, side, Q["TWIG_ANG"] - 2 * i, tl * rng.uniform(.96, 1.04), rng, k=1.0 - 0.03 * i)
    parts += leaf((36.5, 0.0), rot2(X, 44), 10.5, 6.0) + leaf((38.5, 0.0), rot2(X, -42), 10.5, 6.0)
    parts += leaf((L - 0.5, 0.0), X, 11.5, 6.4)
    return union(parts)


# ----------------------------------------------------------------------------
def make_tronco_liso():
    H = P["SEG_H"]
    return A.bark_section(P["TRUNK_R"] + 0.3).extrude(H, 8, 25.0) + A.spigot(H) - union(
        [A.spigot_socket_cutter(-P["TWIST"]), A.core()])


def spray(L, rng):
    """Ramillete para la copa: ángulos cerrados, para que parado a 52° no tenga nada en el aire."""
    X = np.array([1.0, 0.0])
    parts = [A.prism_seg((0, 0), (L, 0), 2.3, 1.0, 2.8, 1.9, 10)]
    n = max(2, int(round((L - 8) / 9.0)))
    for i in range(n):
        x = 4.0 + (L - 13.0) * i / max(1, n - 1)
        side = 1 if i % 2 == 0 else -1
        tl = (L - x) * 0.42 + 5.0
        parts += twig((x, 0.0), X, side, 32.0, tl, rng, first=5.5, step=5.4, leaf_ang=34.0, bend=8.0, k=0.92, out_ang=22.0)
    parts += leaf((L - 4.0, 0), rot2(X, 28), 10.5, 5.6, wedge=True) + leaf((L - 3.0, 0), rot2(X, -28), 10.5, 5.6, wedge=True)
    parts += leaf((L - 0.5, 0), X, 11.5, 6.2, wedge=True)
    return union(parts)


def make_copa():
    H = Q["COPA_H"]
    rng = np.random.RandomState(35)
    prof = [(0.0, P["TRUNK_R"]), (8.0, 7.4), (30.0, 6.0), (60.0, 4.6), (H, 3.2)]
    parts = [Manifold.cylinder(z1 - z0, r0, r1, 32).translate((0, 0, z0)) for (z0, r0), (z1, r1) in zip(prof[:-1], prof[1:])]
    n, elev = 13, 52.0
    for i in range(n):
        f = i / (n - 1)
        z = 4.0 + f * (H - 26)
        L = (58.0 - 35.0 * f ** 1.2) * rng.uniform(.95, 1.05)
        r = float(np.interp(z, [q[0] for q in prof], [q[1] for q in prof]))
        parts.append(apply(spray(L, rng), Rz(i * 137.508) @ T(r - 2.5, 0, z) @ Ry(-elev - 10 * f) @ T(0, 0, -1.2)))
    body = union(parts) ^ Manifold.cube((400, 400, 400)).translate((-200, -200, 0))
    cuts = [A.spigot_socket_cutter(-P["TWIST"]),
            Manifold.cylinder(24.0, P["CORE_D"] / 2, P["CORE_D"] / 2, 32).translate((0, 0, -0.01)),
            Manifold.cylinder(4.2, P["CORE_D"] / 2, 0.1, 32).translate((0, 0, 24.0 - 0.02)),
            Manifold.cube((3.4, 3.4, 9.0), True).translate((0, 0, H - 4.4))]
    return body - union(cuts)


# ----------------------------------------------------------------------------
# armado
# ----------------------------------------------------------------------------
def boughs(t):
    """Ramas del segmento t (1 = el de arriba)."""
    out = []
    for k in range(P["NSOCK"]):
        drop = (t - 1) + (P["NSOCK"] - 1 - k) / P["NSOCK"]
        jit = (A.frac(k * 0.618 + t * 0.382) - 0.5) * 0.7
        out.append(bough(max(0, int(round(1.15 * (drop + 0.5) ** 0.58 - 0.1 + jit))), k + t))
    return out


def bough(n, salt):
    """Rama de n tramos + punta; se bifurca en cada tramo salvo el primero de las largas. Los
    brotes laterales son rectos: si se bifurcaran, chocarían con las ramas vecinas."""
    node = ["rauli_punta", []]
    for i in reversed(range(n)):
        rem = n - i - 1
        if i >= 1 or n <= 2:
            side = 1 if (salt + i) % 2 == 0 else -1
            lat = ["rauli_punta", []]
            for _ in range(min(2, rem)):
                lat = ["rauli_rama", [["m", lat]]]
            node = ["rauli_rama_y" if side > 0 else "rauli_rama_y_espejo", [["s", lat], ["m", node]]]
        else:
            node = ["rauli_rama", [["m", node]]]
    return node


def rows(c):
    """Filas de la tabla para una copa de c segmentos, de arriba abajo. La copa es ovalada: en el
    tercio de abajo se vuelve a filas anteriores, así las ramas se acortan otra vez."""
    top = max(1, math.ceil(0.6 * c))
    return [t if t <= top else max(1, 2 * top - t) for t in range(1, c + 1)]


ZOCALOS = {"rauli_rama": {"m": child_main()},
           "rauli_rama_y": {"m": child_main(), "s": child_side()},
           "rauli_rama_y_espejo": {"m": child_main(), "s": MIRROR_Y @ child_side() @ MIRROR_Y}}

PARTS = {
    "tronco_liso": make_tronco_liso,
    "rauli_rama": lambda: make_rama(False),
    "rauli_rama_y": lambda: make_rama(True),
    "rauli_rama_y_espejo": lambda: make_rama(True).mirror((0, 1, 0)),
    "rauli_punta": make_punta,
    "rauli_copa": make_copa,
}
