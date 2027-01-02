"""
Pehuén (Araucaria araucana), con los mismos encastres que el abeto.

Rasgos que imita: tronco recto y desnudo con corteza en placas, ramas en verticilos (coronas de
cinco a la misma altura) sólo arriba, que salen casi horizontales y se curvan hacia el cielo, y
hojas triangulares en espiral que visten toda la rama.

Piezas propias:
  pehuen_tronco     tramo de tronco desnudo, 40 mm
  pehuen_verticilo  tramo de tronco de 25 mm con 5 zócalos a la misma altura
  pehuen_rama       tramo de rama (se encadena)
  pehuen_horqueta   tramo con dos brotes laterales enfrentados (simétrica: no necesita espejo)
  pehuen_punta      punta de rama
  pehuen_copa       remate del árbol, se imprime parado
  pehuen_pina       piña con piñones, opcional: va en lugar de una punta
Comparte con el abeto: base y estrella.
"""
import math

import numpy as np
from manifold3d import CrossSection, Manifold
from shapely.geometry import MultiPoint, box
from shapely.ops import voronoi_diagram

import arbol as A
from arbol import P, Ry, Rz, T, apply, union

Q = dict(
    PITCH=42.0,     # largo útil de rama y horqueta
    TIP_L=44.0,     # largo de la punta
    TILT=2.0,       # inclinación de las ramas al salir del tronco
    RISE=6.5,       # cada tramo encadenado sube la rama estos grados
    FLOOR=1.95,     # piso bajo el zócalo en su boca (atrás queda más fino por la inclinación)
    W=3.5,          # medio ancho del cuerpo de la rama, sin hojas
    H=5.0,          # alto del cuerpo de la rama, sin hojas
    SIDE_X=6.0,     # dónde nacen los brotes laterales de la horqueta
    SIDE_ANG=36.0,  # la mitad de 72°: los brotes de ramas vecinas corren paralelos y no se cruzan
    SIDE_D=21.5,
    LEAF=5.2,       # separación entre hojas de una misma fila
    WHORL_H=25.0,   # alto del verticilo
    WHORL_Z=14.0,   # altura de los zócalos en el verticilo
    NW=5,           # ramas por verticilo
    TW=36.0,        # giro entre tramos: cada verticilo cae en los huecos del anterior
    LISO_H=40.0,
    COPA_H=54.0,
)


# ----------------------------------------------------------------------------
# hojas
# ----------------------------------------------------------------------------
def leaf3(c, d, n, r, s=1.0, clamp=False, tw=1.75):
    """Hoja triangular con quilla. c: punto del eje, d: dirección de la rama, n: normal hacia
    afuera, r: distancia del eje a la superficie. Con clamp no deja voladizos de más de 45°."""
    t = np.cross(d, n)
    b = n * (r - 0.7)
    front = c + d * 2.7 * s + b
    v = d * 3.0 * s + n * 3.0 * s
    if clamp:
        hz = math.hypot(v[0], v[1])
        if v[2] < hz * 1.15:
            v = np.array([v[0], v[1], hz * 1.15])
    tip = front + v
    pts = [c + b - t * tw * s, c + b + t * tw * s,
           front - t * 0.72 * tw * s, front + t * 0.72 * tw * s,
           c + d * 2.0 * s + n * (r + 1.0 * s),
           tip - t * 0.28, tip + t * 0.28, tip - d * 0.6 * s + n * 0.15]
    return Manifold.hull_points(np.array(pts))


def leaf_flat(x, side, w, s=1.0):
    """Hoja lateral apoyada en la cama."""
    y = side * (w - 0.9)
    pts = []
    for px, py, h in ((x, y, 1.6), (x + 4.4 * s, y, 1.6), (x + 5.4 * s, side * (w + 1.7 * s), 1.4),
                      (x + 6.8 * s, side * (w + 3.0 * s), 1.0), (x + 6.4 * s, side * (w + 3.1 * s), 1.0)):
        pts += [(px, py, 0.0), (px, py, h)]
    return Manifold.hull_points(np.array(pts))


# ----------------------------------------------------------------------------
# rama: cuerpo de panza plana (se imprime acostado) vestido de hojas
# ----------------------------------------------------------------------------
def section(x, w, h):
    yz = [(-0.86 * w, 0), (-w, 0.22 * h), (-0.84 * w, 0.62 * h), (-0.4 * w, h),
          (0.4 * w, h), (0.84 * w, 0.62 * h), (w, 0.22 * h), (0.86 * w, 0)]
    return [(x, y, z) for y, z in yz]


def rope(st, x0, x1, rng, taper=lambda x: 1.0, skip=None):
    """st: estaciones (x, medio ancho, alto). Hojas entre x0 y x1."""
    parts = [Manifold.hull_points(np.array(section(*a) + section(*b))) for a, b in zip(st[:-1], st[1:])]
    xs, ws, hs = zip(*st)
    ex = np.array([1.0, 0, 0])
    rows = [(s, k) for k in range(3) for s in (-1, 1)]
    for j, (side, k) in enumerate(rows):
        x = x0 + ((j * 0.382 * 2 + 0.1) % 1.0) * Q["LEAF"]
        while x < x1:
            if not (skip and skip(x, side, k)):
                s = taper(x) * rng.uniform(0.92, 1.08)
                w, h = float(np.interp(x + 1.5, xs, ws)), float(np.interp(x + 1.5, xs, hs))
                if k == 0:
                    parts.append(leaf_flat(x, side, w, s))
                else:
                    a = math.radians((44, 76)[k - 1])
                    n = np.array([0, side * math.cos(a), math.sin(a)])
                    y, z = ((0.80 * w, 0.72 * h), (0.40 * w, h))[k - 1]
                    parts.append(leaf3(np.array([x, side * y, z]), ex, n, 0.0, s, tw=1.4 if k == 1 else 1.75))
            x += Q["LEAF"]
    return union(parts)


def underside(L, w):
    """Rombos grabados en la cara de abajo, para que tampoco esa cara quede lisa."""
    cuts = []
    for s in (-1, 1):
        x = 1.0
        while x < L:
            m = T(x, 0, 0) @ Rz(s * 52)
            cuts.append(apply(Manifold.cube((2.6 * w, 0.8, 0.8), True), m))
            x += Q["LEAF"]
    return union(cuts)


def child_main():
    return T(Q["PITCH"], 0, Q["FLOOR"]) @ Ry(-Q["RISE"])


def child_side(side):
    a = math.radians(Q["SIDE_ANG"])
    return T(Q["SIDE_X"] + Q["SIDE_D"] * math.cos(a), side * Q["SIDE_D"] * math.sin(a), Q["FLOOR"]) @ \
        Rz(side * Q["SIDE_ANG"]) @ Ry(-Q["RISE"])


def keepout():
    """Lugar que ocupa el arranque de la pieza que se encastra: se le resta a la pieza madre."""
    w, h = Q["W"] + 0.35, Q["H"] + 0.35
    return Manifold.hull_points(np.array(section(-0.01, w, h) + section(9.0, w, h))).translate((0, 0, -0.15)) + \
        Manifold.cube((9.0, 2 * w + 7.4, 2.2)).translate((2.2, -w - 3.7, -0.2))


NODE_W = (P["PW"] + 2 * P["CL"] + 3.4) / 2
NODE_H = Q["FLOOR"] + P["PT"] + P["CL"] + P["ROOF"]


def stations(L):
    return [(0.0, Q["W"], Q["H"] * 0.86), (4.0, Q["W"], Q["H"]), (max(5.0, L - 14.0), Q["W"], Q["H"]),
            (L - 10.5, NODE_W, NODE_H), (L, NODE_W, NODE_H)]


def make_rama(fork=False, main=None, hueco=None):
    """main y hueco: marco del zócalo de adelante y lugar libre para la pieza siguiente (los cambia el joven)."""
    rng = np.random.RandomState(21 if fork else 20)
    L = Q["PITCH"]
    frames = [child_main() if main is None else main]
    skip = None
    parts = []
    if fork:
        jx, D = Q["SIDE_X"], Q["SIDE_D"]
        skip = lambda x, side, k: k < 2 and jx - 5 < x < jx + 11
        for side in (-1, 1):
            f = child_side(side)
            frames.append(f)
            st = [(0.0, Q["W"], Q["H"]), (D - 12.0, Q["W"] + 0.3, Q["H"]), (D - 10.0, NODE_W, NODE_H), (D, NODE_W, NODE_H)]
            arm = rope(st, 3.5, D - 3.4, rng, skip=lambda x, sd, k, s=side: k < 2 and sd == -s and x < 8.5)
            parts.append(apply(arm, T(jx, 0, 0) @ Rz(side * Q["SIDE_ANG"])))
            parts.append(A.node_block(f, back=P["PL"] + 3.0))
    parts += [A.plug(), rope(stations(L), 2.4, L - 3.4, rng, skip=skip), A.node_block(frames[0], back=P["PL"] + 3.5)]
    body = union(parts)
    cuts = [apply(A.socket_cutter(), f) for f in frames] + [apply(hueco or keepout(), f) for f in frames]
    cuts.append(underside(L - 2, NODE_W))
    return body - union(cuts)


def make_punta():
    rng = np.random.RandomState(22)
    L = Q["TIP_L"]
    st = [(0.0, Q["W"], Q["H"] * 0.86), (4.0, Q["W"], Q["H"]), (L * 0.6, Q["W"] * 0.92, Q["H"] * 0.95),
          (L - 6, Q["W"] * 0.74, Q["H"] * 0.8), (L - 2.5, Q["W"] * 0.4, Q["H"] * 0.6)]
    tap = lambda x: 1.0 - 0.18 * max(0.0, x / L - 0.5) * 2
    parts = [A.plug(), rope(st, 2.4, L - 6.5, rng, taper=tap)]
    # roseta terminal: hojas apretadas que cierran la rama
    for a, s in ((0, 1.0), (24, .95), (-24, .95), (50, .9), (-50, .9)):
        m = T(L - 6.0, 0, 0) @ Rz(a)
        parts.append(apply(Manifold.hull_points(np.array(
            [(0, -1.7, 0), (0, 1.7, 0), (0, -1.5, 1.7), (0, 1.5, 1.7), (4.5 * s, -1.2, 0), (4.5 * s, 1.2, 0),
             (4.5 * s, 0, 2.0), (8.0 * s, -.3, 0), (8.0 * s, .3, 0), (8.0 * s, -.3, .9), (8.0 * s, .3, .9)])), m))
    for a in (-32, 0, 32):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a)), 0.0])
        parts.append(leaf3(np.array([L - 6.5, 0, 0]) + d * 1.0, d, np.array([0, 0, 1.0]), 3.2, 0.9))
    return union(parts) - underside(L - 4, Q["W"])


# ----------------------------------------------------------------------------
# tronco con corteza en placas
# ----------------------------------------------------------------------------
def plated(H, seed, r0=9.9, r1=10.7, cols=9, row_h=7.4):
    """Cilindro cubierto de placas poligonales (Voronoi irregular, cierra al dar la vuelta)."""
    rng = np.random.RandomState(seed)
    C = 2 * math.pi * r1
    rows = max(2, int(round(H / row_h)))
    dz, ds = H / rows, C / cols
    pts = [((c + 0.5 * (r % 2) + rng.uniform(-.24, .24)) * ds, (r + 0.5 + rng.uniform(-.2, .2)) * dz)
           for r in range(rows) for c in range(cols)]
    wrap = [(s + k * C, z) for s, z in pts for k in (-1, 0, 1)]
    wrap += [(s, -z) for s, z in wrap] + [(s, 2 * H - z) for s, z in wrap]   # borde recto arriba y abajo
    cells = voronoi_diagram(MultiPoint(wrap), envelope=box(-C, -H, 2 * C, 2 * H))
    parts = [Manifold.cylinder(H, r0, r0, 72)]
    for g in cells.geoms:
        c = g.centroid
        if not (0 <= c.x < C and 0 < c.y < H):
            continue
        rad = r1 + rng.uniform(-.25, .2)
        lay = []
        for poly, r in ((g.buffer(-0.3), r0 - 0.4), (g.buffer(-0.35), r0 + 0.1), (g.buffer(-0.95), rad)):
            if poly.is_empty:
                break
            if poly.geom_type == "MultiPolygon":
                poly = max(poly.geoms, key=lambda q: q.area)
            ring = poly.exterior.segmentize(1.6)
            for s, z in ring.coords:
                a = s / r1
                lay.append((r * math.cos(a), r * math.sin(a), min(H, max(0.0, z))))
        parts.append(Manifold.hull_points(np.array(lay)))
    return union(parts)


def trunk_cuts():
    return [A.spigot_socket_cutter(-Q["TW"]), A.core()]


def make_tronco():
    H = Q["LISO_H"]
    return plated(H, 4) + A.spigot(H) - union(trunk_cuts())


def whorl_frames():
    return [Rz(k * 360.0 / Q["NW"]) @ T(P["MOUTH_R"], 0, Q["WHORL_Z"]) @ Ry(-Q["TILT"]) @ T(0, 0, -P["PT"] / 2)
            for k in range(Q["NW"])]


def make_verticilo():
    H = Q["WHORL_H"]
    fr = whorl_frames()
    body = union([plated(H, 6)] + [A.boss(f) for f in fr]) ^ Manifold.cylinder(H, 40, 40, 64)
    body = body + A.spigot(H)
    return body - union([apply(A.trunk_socket_cutter(), f) for f in fr] + trunk_cuts())


# ----------------------------------------------------------------------------
# copa: ramas redondas en 3D que suben a 45° o más (se imprime parada, sin soportes)
# ----------------------------------------------------------------------------
def rope3(pts, radii, s=1.0, ds=0.8, phase=0.0, s0=0.0):
    pts = [np.array(p, float) for p in pts]
    parts = [A.capsule(a, b, ra, rb, 12) for a, b, ra, rb in zip(pts[:-1], pts[1:], radii[:-1], radii[1:])]
    seg = [np.linalg.norm(b - a) for a, b in zip(pts[:-1], pts[1:])]
    cum = np.concatenate([[0], np.cumsum(seg)])
    x, k = s0, 0
    while x < cum[-1]:
        i = min(len(seg) - 1, int(np.searchsorted(cum, x, "right")) - 1)
        d = (pts[i + 1] - pts[i]) / seg[i]
        c = pts[i] + d * (x - cum[i])
        ref = np.array([0, 0, 1.0]) if abs(d[2]) < 0.95 else np.array([1.0, 0, 0])
        u = np.cross(d, ref); u /= np.linalg.norm(u)
        v = np.cross(d, u)
        a = math.radians(phase + k * 137.508)
        parts.append(leaf3(c, d, u * math.cos(a) + v * math.sin(a), float(np.interp(x, cum, radii)), s, clamp=True))
        x += ds; k += 1
    # roseta terminal
    d = (pts[-1] - pts[-2]) / seg[-1]
    ref = np.array([1.0, 0, 0]) if abs(d[2]) > 0.95 else np.array([0, 0, 1.0])
    u = np.cross(d, ref); u /= np.linalg.norm(u); v = np.cross(d, u)
    for j in range(5):
        a = math.radians(j * 72)
        parts.append(leaf3(pts[-1] - d * 0.5, d, u * math.cos(a) + v * math.sin(a), radii[-1] * 0.7, s, clamp=True))
    return union(parts)


def make_copa():
    H = Q["COPA_H"]
    parts = [Manifold.cylinder(6, 10.3, 9.0, 48), Manifold.cylinder(16, 9.0, 5.4, 48).translate((0, 0, 6))]
    parts.append(rope3([(0, 0, 18), (0, 0, 34), (0, 0, H - 1)], [5.4, 4.6, 3.6], 1.0, 0.75))
    for n, z0, L, e0, e1, off in ((5, 5.0, 68.0, 45, 53, 0.0), (5, 17.0, 52.0, 46, 62, 36.0)):
        for j in range(n):
            phi = math.radians(off + j * 360 / n)
            r, z = 5.0, z0
            pts = []
            m = 7
            for i in range(m + 1):
                pts.append((r * math.cos(phi), r * math.sin(phi), z))
                e = math.radians(e0 + (e1 - e0) * i / (m - 1))
                r += math.cos(e) * L / m; z += math.sin(e) * L / m
            parts.append(rope3(pts, list(np.linspace(3.4, 2.5, m + 1)), 0.95, 0.85, j * 50.0, 6.0))
    body = union(parts) ^ Manifold.cube((400, 400, 400)).translate((-200, -200, 0))
    bore = 20.0
    cuts = [A.spigot_socket_cutter(-Q["TW"]),
            Manifold.cylinder(bore, P["CORE_D"] / 2, P["CORE_D"] / 2, 32).translate((0, 0, -0.01)),
            Manifold.cylinder(4.2, P["CORE_D"] / 2, 0.1, 32).translate((0, 0, bore - 0.02)),
            Manifold.cube((3.4, 3.4, 9.0), True).translate((0, 0, H - 4.4)),
            Manifold.cylinder(20, 3.0, 3.0, 24).translate((0, 0, H + 0.1))]
    return body - union(cuts)


PINA_R, PINA_Z = 10.5, 6.8


def make_pina():
    """Piña globosa con los piñones asomando. Se imprime con el enchufe para arriba."""
    R = PINA_R
    zc = PINA_Z   # la esfera se corta abajo para que apoye
    parts = [Manifold.sphere(R - 0.8, 40).translate((0, 0, zc))]
    n = 130
    for i in range(n):
        cz = 1 - 2 * (i + 0.5) / n
        a = math.radians(i * 137.508)
        rr = math.sqrt(1 - cz * cz)
        nrm = np.array([rr * math.cos(a), rr * math.sin(a), cz])
        if cz > 0.79 or cz < -0.52:
            continue        # ni donde va el enchufe ni donde quedarían en el aire
        t = np.array([-math.sin(a), math.cos(a), 0.0]); b = np.cross(nrm, t)
        c = np.array([0, 0, zc])
        pts = [c + nrm * (R - 1.4) + t * 1.45, c + nrm * (R - 1.4) - t * 1.45, c + nrm * (R - 1.4) + b * 1.6,
               c + nrm * (R - 1.4) - b * 1.6, c + nrm * (R + 0.75) + t * .35, c + nrm * (R + 0.75) - t * .35]
        parts.append(Manifold.hull_points(np.array(pts)))
    body = union(parts) ^ Manifold.cube((100, 100, 100)).translate((-50, -50, 0))
    top = zc + R - 0.6
    w, t, c, L = P["PW"], P["PT"], P["PC"], P["PL"]
    cs = lambda ww, tt, cc: CrossSection([[(-ww / 2 + cc, -tt / 2), (ww / 2 - cc, -tt / 2), (ww / 2, -tt / 2 + cc),
                                           (ww / 2, tt / 2 - cc), (ww / 2 - cc, tt / 2), (-ww / 2 + cc, tt / 2),
                                           (-ww / 2, tt / 2 - cc), (-ww / 2, -tt / 2 + cc)]])
    peg = cs(w, t, c).extrude(L + 2.0).translate((0, 0, top - 3.0)) + \
        cs(w, t, c).extrude(1.0, 0, 0.0, (0.86, 0.7)).translate((0, 0, top + L - 1.0))
    seat = Manifold.cylinder(1.6, 5.2, 4.2, 32).translate((0, 0, top - 1.6))
    return body + seat + peg


# de la posición de impresión de la piña al marco de la rama (enchufe hacia -x)
PINA_LOCAL = np.array([[0, 0, -1.0, PINA_Z + PINA_R - 0.6 + 0.3], [1.0, 0, 0, 0], [0, -1.0, 0, P["PT"] / 2], [0, 0, 0, 1.0]])


# ----------------------------------------------------------------------------
# armado
# ----------------------------------------------------------------------------
def boughs(t):
    """Ramas del verticilo t (1 = el de arriba): una receta por zócalo."""
    out = []
    for k in range(Q["NW"]):
        jit = (A.frac(k * 0.618 + t * 0.382) - 0.5) * 0.6
        n = max(0, int(round(1.05 * t ** 0.57 - 0.15 + jit)))
        out.append(bough(n, t, k))
    return out


def bough(n, t, k):
    tip = ["pehuen_punta", []]
    if n == 0:
        return tip

    def lat(m):
        nd = tip
        for _ in range(m):
            nd = ["pehuen_rama", [["m", nd]]]
        return nd

    forks = {0} if n == 1 else set(range(1, n)) | ({0} if n == 2 else set())
    node = tip
    for i in reversed(range(n)):
        rem = n - i - 1
        if i in forks:
            m = min(2 if i == min(forks) else 1, rem)
            right = lat(m)
            left = lat(m)
            if t >= 3 and i == min(forks) and (k + 2 * t) % 5 == 0:
                left = ["pehuen_pina", []]      # una piña por verticilo
            node = ["pehuen_horqueta", [["i", left], ["d", right], ["m", node]]]
        else:
            node = ["pehuen_rama", [["m", node]]]
    return node


PARTS = {
    "pehuen_tronco": make_tronco,
    "pehuen_verticilo": make_verticilo,
    "pehuen_rama": lambda: make_rama(False),
    "pehuen_horqueta": lambda: make_rama(True),
    "pehuen_punta": make_punta,
    "pehuen_copa": make_copa,
    "pehuen_pina": make_pina,
}
