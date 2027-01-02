"""
Pehuén joven: la misma araucaria antes de perder las ramas de abajo.

Rasgos que imita: cono desde el suelo, tronco verde vestido de hojas que se ve entre piso y piso,
coronas de cinco ramas bien separadas, y puntas que doblan hacia el cielo como un candelabro.

Piezas propias:
  pehuen_joven_tronco   tramo de tronco con hojas y 5 zócalos a la misma altura
  pehuen_joven_rama     tramo de rama que baja un poco: aplana las ramas largas
  pehuen_joven_punta    punta de rama curvada hacia arriba (se imprime de costado)
  pehuen_joven_copa     guía larga con dos coronas chicas, se imprime parada
Comparte con el pehuén adulto la horqueta, y con todas las especies la base y la estrella.
"""
import math

import numpy as np
from manifold3d import Manifold

import arbol as A
import pehuen as PE
from arbol import P, Ry, Rz, T, apply, union

Q = dict(
    SEG_H=50.0,     # alto de cada piso
    WHORL_Z=16.0,   # altura de los zócalos dentro del tramo
    TILT=20.0,      # inclinación de las ramas al salir del tronco
    BAJA=11.0,      # grados que baja la rama después de cada tramo recto
    FLOOR=1.4,      # piso bajo el zócalo de ese tramo
    NW=5,           # ramas por piso
    TW=36.0,        # giro entre pisos: cada rama cae en el hueco de las de arriba
    TIP_L=56.0,     # largo de la punta, medido sobre la curva
    CURVA=45.0,     # cuánto dobla la punta hacia arriba
    TIP_W=3.0,      # medio ancho de la punta, sin hojas
    TIP_H=6.5,      # alto de la punta tal como se imprime, sin hojas
    LEAF=5.0,       # separación entre hojas de una misma fila
    COPA_H=100.0,
)


# ----------------------------------------------------------------------------
# punta curva: se imprime acostada de lado, con la curva dibujada en la cama
# ----------------------------------------------------------------------------
def leaf_side(c, d, v, w, s):
    """Hoja de costado: nace en la cama y sube a 45° mientras se aleja, así no necesita soportes."""
    out, run = 2.9 * s, 0.75
    zt = (out + run) * 1.06
    up = np.array([0, 0, 1.0])
    p = lambda a, b, z: c + d * a * s + v * b + up * z
    return Manifold.hull_points(np.array([
        p(0, w - run - 0.6, 0), p(0, w - run, 0), p(0, w - run, 2.5 * s),
        p(3.6, w - run - 0.6, 0), p(3.6, w - run, 0), p(3.6, w - run, 2.9 * s),
        p(2.2, w + 0.9 * s, 1.8 * s), p(2.2, w + 0.9 * s, 2.7 * s),
        p(6.3, w + out, zt), p(6.3, w + out, zt + 0.5), p(5.7, w + out - 0.2, zt + 0.5)]))


def eje_punta(n=28):
    """Puntos y rumbo del eje de la punta: dobla fuerte al principio y termina casi derecha."""
    L, x0 = Q["TIP_L"], 4.0       # los primeros milímetros son rectos: ahí va el encastre
    s = np.linspace(0, L, n + 1)
    u = np.clip((s - x0) / (L - x0), 0, 1)
    th = np.radians(Q["CURVA"]) * (1 - (1 - u) ** 2)
    mid = (th[:-1] + th[1:]) / 2
    ds = np.diff(s)
    x = np.concatenate([[0], np.cumsum(np.cos(mid) * ds)])
    y = np.concatenate([[0], np.cumsum(np.sin(mid) * ds)])
    return s, x, y, th


def make_punta():
    rng = np.random.RandomState(31)
    L = Q["TIP_L"]
    s, x, y, th = eje_punta()
    at = lambda q: (float(np.interp(q, s, x)), float(np.interp(q, s, y)), float(np.interp(q, s, th)))
    wid = lambda q: float(np.interp(q, [0, L * 0.55, L - 7, L - 3], [1.0, 0.95, 0.78, 0.5]))

    def marco(q):
        px, py, a = at(q)
        d = np.array([math.cos(a), math.sin(a), 0.0])
        return np.array([px, py, 0.0]), d, np.array([-d[1], d[0], 0.0])

    def corte(q):
        c, _, v = marco(q)
        w, h = Q["TIP_W"] * wid(q), Q["TIP_H"] * (0.35 + 0.65 * wid(q))
        perfil = [(-0.7 * w, 0), (-w, 0.24 * h), (-0.96 * w, 0.62 * h), (-0.46 * w, h),
                  (0.46 * w, h), (0.96 * w, 0.62 * h), (w, 0.24 * h), (0.7 * w, 0)]
        return [tuple(c + v * a + np.array([0, 0, z])) for a, z in perfil]

    qs = [q for q in s if q < L - 3] + [L - 3]
    cuerpo = union([Manifold.hull_points(np.array(corte(a) + corte(b))) for a, b in zip(qs[:-1], qs[1:])])
    # la cara que apoya lleva surcos grabados, para que tampoco ese lado quede liso. No cruzan el
    # centro: queda un nervio continuo y la primera capa sale en una sola pieza, bien agarrada a la cama
    surcos, q = [], 5.0
    while q < L - 4:
        c, d, v = marco(q)
        m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 3] = d, v, c
        for sg in (-1, 1):
            g = [(a, b, z) for a in (-7.0, 7.0) for b, z in ((-0.62, -0.01), (0.62, -0.01), (0, 0.7))]
            surcos.append(apply(Manifold.hull_points(np.array(g)), m @ Rz(sg * 40)))
        q += Q["LEAF"]
    nervio = []
    for a, b in zip(qs[:-1], qs[1:]):
        pts = [tuple(c + v * e + np.array([0, 0, z])) for c, _, v in (marco(a), marco(b)) for e in (-0.75, 0.75) for z in (-0.1, 1.0)]
        nervio.append(Manifold.hull_points(np.array(pts)))
    parts = [cuerpo - (union(surcos) - union(nervio))]
    # hojas: a los costados, en los dos flancos de arriba y en el lomo
    filas = [("lado", -1, 0.0), ("lado", 1, 0.5), ("flanco", -1, 0.55), ("flanco", 1, 0.05), ("lomo", 0, 0.3)]
    up = np.array([0, 0, 1.0])
    for tipo, sg, fase in filas:
        q = 4.6 + fase * Q["LEAF"]
        while q < L - 7.0:
            c, d, v = marco(q)
            k = (0.55 + 0.45 * wid(q)) * rng.uniform(0.95, 1.1)
            w, h = Q["TIP_W"] * wid(q), Q["TIP_H"] * (0.35 + 0.65 * wid(q))
            if tipo == "lado":
                parts.append(leaf_side(c, d, v * sg, w, k))
            elif tipo == "flanco":
                a = math.radians(48)
                n = v * sg * math.cos(a) + up * math.sin(a)
                parts.append(PE.leaf3(c + v * sg * 0.74 * w + up * 0.8 * h, d, n, 0.0, k, tw=1.5))
            else:
                parts.append(PE.leaf3(c + up * h, d, up, 0.0, k))
            q += Q["LEAF"]
    # remate: hojas apretadas que cierran la rama
    c, d, v = marco(L - 6.0)
    for a, k in ((0, 1.0), (26, .95), (-26, .95), (54, .85), (-54, .85)):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        e, f = d * ca + v * sa, v * ca - d * sa
        pts = [c + e * p + f * q + up * z for p, q, z in
               ((0, -1.8, 0), (0, 1.8, 0), (0, -1.6, 2.8), (0, 1.6, 2.8), (4.6 * k, -1.3, 0.3), (4.6 * k, 1.3, 0.3),
                (4.6 * k, 0, 3.2), (8.4 * k, -.3, 2.2), (8.4 * k, .3, 2.2), (8.4 * k, 0, 2.8))]
        parts.append(Manifold.hull_points(np.array(pts)))
    for a in (-34, 0, 34):
        e = d * math.cos(math.radians(a)) + v * math.sin(math.radians(a))
        parts.append(PE.leaf3(c - d * 0.5 + e, e, up, 4.2, 0.95))
    # enchufe de canto: el mismo octógono, girado
    plug = A.plug().transform(np.linalg.inv(PUNTA_LOCAL)[:3, :].tolist())
    return union(parts) + plug


# de la posición de impresión de la punta (de costado) al marco de la rama
PUNTA_LOCAL = np.array([[1.0, 0, 0, 0], [0, 0, -1.0, P["PW"] / 2], [0, 1.0, 0, P["PT"] / 2], [0, 0, 0, 1.0]])


# ----------------------------------------------------------------------------
# tramo recto: el del adulto, con el zócalo de adelante apuntando hacia abajo
# ----------------------------------------------------------------------------
def child_main():
    return T(PE.Q["PITCH"], 0, Q["FLOOR"]) @ Ry(Q["BAJA"])


def make_rama():
    hueco = PE.keepout() + Manifold.cube((9.0, 7.8, 2.4)).translate((-0.01, -3.9, -2.3))   # la punta curva asoma por debajo
    return PE.make_rama(False, child_main(), hueco)


# ----------------------------------------------------------------------------
# tronco vestido de hojas
# ----------------------------------------------------------------------------
def leafy(H, rad, rng, s=1.6, dz=5.5, cols=10):
    """Hojas en filas alternadas sobre un tronco de radio rad(z). Con 10 por fila, el giro de 36°
    entre tramos hace que el dibujo siga de una pieza a la otra."""
    parts = []
    r, z = 0, 0.0
    while z < H - 2.0:
        for c in range(cols):
            a = (c + 0.5 * (r % 2)) * 360.0 / cols
            k0 = s * rng.uniform(0.93, 1.06)
            k = min(k0, (H - z) / 6.3)     # las de la última fila son cortas, para no pasar al tramo de arriba
            n = np.array([math.cos(math.radians(a)), math.sin(math.radians(a)), 0.0])
            parts.append(PE.leaf3(np.array([0, 0, z]), np.array([0, 0, 1.0]), n, rad(z), k, clamp=True, tw=1.75 * k0 / k))
        r += 1; z += dz
    return parts


def whorl_frames():
    return [Rz(k * 360.0 / Q["NW"]) @ T(P["MOUTH_R"], 0, Q["WHORL_Z"]) @ Ry(-Q["TILT"]) @ T(0, 0, -P["PT"] / 2)
            for k in range(Q["NW"])]


def cuello(f):
    """Cuello de rama: va de la boca del zócalo al tronco. La panza sube a 53°, así las escamas que
    lleva encima quedan a 45° y se imprimen sin soportes."""
    zc, cl = P["PT"] / 2, P["CL"]
    w, t = P["PW"] / 2 + cl, P["PT"] / 2 + cl
    loc = []
    for x, a, b in ((0.0, 1.7, 1.7), (-6.4, 2.6, 2.8), (-11.7, 3.6, 4.0)):
        for i in range(20):
            e = 2 * math.pi * i / 20
            arriba = 2.6 if math.sin(e) > 0 else 0.0     # lugar para el techo a dos aguas del zócalo
            loc.append((x, (w + a) * math.cos(e), zc + (t + b + arriba) * math.sin(e), 1.0))
    h = (np.array(loc) @ f.T)[:, :3]
    ur = np.array([f[0, 3], f[1, 3], 0.0]) / math.hypot(f[0, 3], f[1, 3])
    ut = np.array([-ur[1], ur[0], 0.0])
    z0 = h[:20, 2].min() - (P["MOUTH_R"] - 9.0) * 1.5
    panza = [ur * 9.0 + ut * q + np.array([0, 0, z0 - abs(q) * 0.3]) for q in np.linspace(-4.5, 4.5, 5)]
    return Manifold.hull_points(np.concatenate([h, np.array(panza)]))


def hojas_cuello(f, cuerpo, rng):
    """Hojas paradas arriba del cuello y escamas superpuestas, como tejas, en la panza."""
    d, lat, up = f[:3, 0], f[:3, 1], f[:3, 2]
    parts = []
    for x, a, r, s in ((-7.2, 90, 6.4, 1.25), (-7.0, 40, 5.9, 1.2), (-7.0, 140, 5.9, 1.2), (-4.4, 65, 5.6, 1.0),
                       (-4.4, 115, 5.6, 1.0), (-4.6, 12, 5.0, 1.0), (-4.6, 168, 5.0, 1.0)):
        n = lat * math.cos(math.radians(a)) + up * math.sin(math.radians(a))
        c = (f @ np.array([x, 0, P["PT"] / 2, 1.0]))[:3]
        parts.append(PE.leaf3(c, d, n, r, s * rng.uniform(0.95, 1.05), clamp=True))
    # la superficie de la panza se busca tirando rayos desde el eje del cuello (es convexo)
    m = cuerpo.to_mesh()
    v = np.asarray(m.vert_properties)[:, :3]; tri = v[np.asarray(m.tri_verts)]
    nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); nn /= np.linalg.norm(nn, axis=1)[:, None]
    hh = (nn * tri[:, 0]).sum(1)

    def piel(x, a):
        o = (f @ np.array([x, 0, P["PT"] / 2, 1.0]))[:3]
        u = lat * math.cos(math.radians(a)) + up * math.sin(math.radians(a))
        k = nn @ u
        t = np.where(k > 1e-6, (hh - nn @ o) / np.maximum(k, 1e-6), 1e9)
        return o + u * t.min(), nn[int(t.argmin())]

    for x, angs in ((-10.2, (225, 255, 285, 315)), (-7.7, (205, 240, 270, 300, 335)), (-5.2, (188, 222, 255, 285, 318, 352)),
                    (-2.9, (205, 240, 270, 300, 335))):
        for a in angs:
            p0, n = piel(x, a)
            p1, _ = piel(min(-0.15, x + 3.6), a)
            t = p1 - p0; L = np.linalg.norm(t); t /= L
            b = np.cross(n, t); b /= np.linalg.norm(b)
            w = 1.9 * rng.uniform(0.92, 1.05)
            # la base queda hundida en el cuello y sólo asoma la punta: así nada arranca en el aire
            pts = [p0 - n * 0.1, p0 + b * w - n * 0.7, p0 - b * w - n * 0.7, p0 - n * 1.2,
                   p0 + t * 0.55 * L + b * w * 0.8 + n * 0.1, p0 + t * 0.55 * L - b * w * 0.8 + n * 0.1,
                   p1 + n * 0.5 + b * 0.25, p1 + n * 0.5 - b * 0.25, p1 - n * 0.8]
            parts.append(Manifold.hull_points(np.array(pts)))
    return parts


def make_tronco():
    H = Q["SEG_H"]
    rng = np.random.RandomState(41)
    fr = whorl_frames()
    parts = [Manifold.cylinder(H, 9.9, 9.9, 72)] + leafy(H, lambda z: 9.9, rng)
    for f in fr:
        c = cuello(f)
        parts += [c] + hojas_cuello(f, c, rng)
    body = union(parts) ^ Manifold.cylinder(H, 40, 40, 64)
    body = body + A.spigot(H)
    cuts = [apply(A.trunk_socket_cutter(), f) for f in fr] + [apply(PE.keepout(), f) for f in fr]
    return body - union(cuts + [A.spigot_socket_cutter(-Q["TW"]), A.core()])


# ----------------------------------------------------------------------------
# copa: la guía y dos coronas de ramas que suben a 45° o más (se imprime parada, sin soportes)
# ----------------------------------------------------------------------------
def make_copa():
    H = Q["COPA_H"]
    rng = np.random.RandomState(43)
    zs, rs = [0, 4, 20, 44, 72, H], [9.9, 9.6, 6.9, 5.4, 4.5, 3.7]
    rad = lambda z: float(np.interp(z, zs, rs))
    parts = [Manifold.cylinder(b - a, ra, rb, 48).translate((0, 0, a)) for a, b, ra, rb in zip(zs[:-1], zs[1:], rs[:-1], rs[1:])]
    parts += leafy(31.0, rad, rng, 1.5, 5.5, 10)
    parts.append(PE.rope3([(0, 0, 24), (0, 0, 44), (0, 0, 72), (0, 0, H - 2)], [6.5, 5.4, 4.5, 3.6], 1.25, 0.95))
    for z0, L, e0, e1, off, r0, r1, s in ((3.0, 56.0, 45, 72, 0.0, 3.5, 2.6, 1.0), (41.0, 34.0, 47, 72, 36.0, 3.0, 2.4, 0.95)):
        for j in range(Q["NW"]):
            phi = math.radians(off + j * 360.0 / Q["NW"])
            m = 7
            r, z, pts = rad(z0) - 3.0, z0, []
            for i in range(m + 1):
                pts.append((r * math.cos(phi), r * math.sin(phi), z))
                e = math.radians(e0 + (e1 - e0) * i / (m - 1))
                r += math.cos(e) * L / m; z += math.sin(e) * L / m
            parts.append(PE.rope3(pts, list(np.linspace(r0, r1, m + 1)), s, 0.85, j * 50.0, 5.0))
    body = union(parts) ^ Manifold.cube((400, 400, 400)).translate((-200, -200, 0))
    bore = 22.0
    cuts = [A.spigot_socket_cutter(-Q["TW"]),
            Manifold.cylinder(bore, P["CORE_D"] / 2, P["CORE_D"] / 2, 32).translate((0, 0, -0.01)),
            Manifold.cylinder(4.2, P["CORE_D"] / 2, 0.1, 32).translate((0, 0, bore - 0.02)),
            Manifold.cube((3.4, 3.4, 9.0), True).translate((0, 0, H - 4.4)),
            Manifold.cylinder(20, 3.0, 3.0, 24).translate((0, 0, H + 0.1))]
    return body - union(cuts)


# ----------------------------------------------------------------------------
# armado
# ----------------------------------------------------------------------------
def boughs(t):
    """Ramas del piso t (1 = el de arriba): una receta por zócalo."""
    out = []
    for k in range(Q["NW"]):
        jit = (A.frac(k * 0.618 + t * 0.382) - 0.5) * 0.5
        out.append(bough(max(0, int(round(0.47 * (t - 1) ** 0.85 + jit)))))
    return out


def bough(n):
    """Rama de n tramos y una punta. Los tramos rectos (bajan) y las horquetas (suben) se compensan."""
    C = ["pehuen_joven_punta", []]
    B = lambda m: ["pehuen_joven_rama", [["m", m]]]
    H = lambda lat, m: ["pehuen_horqueta", [["i", lat], ["d", lat], ["m", m]]]
    if n == 0:
        return C
    if n == 1:
        return H(C, C)
    if n == 2:
        return B(H(C, C))
    if n == 3:
        return B(H(C, H(C, C)))
    if n == 4:
        return B(H(B(C), B(H(C, C))))
    if n == 5:
        return B(H(B(C), B(H(C, H(C, C)))))
    return B(H(B(C), B(H(B(C), B(H(C, C))))))


PARTS = {
    "pehuen_joven_tronco": make_tronco,
    "pehuen_joven_rama": make_rama,
    "pehuen_joven_punta": make_punta,
    "pehuen_joven_copa": make_copa,
}
