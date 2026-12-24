#!/usr/bin/env python3
"""
Árbol de Navidad modular para impresión FDM.

Piezas (todas comparten el mismo encastre octogonal "enchufe/zócalo"):
  tronco       segmento de tronco de 40 mm con 5 zócalos en espiral (filotaxis)
  rama_ext     tramo de rama: enchufe atrás, zócalo adelante (se encadenan)
  rama_y       tramo con brote lateral (bifurcación); rama_y_espejo es la misma pieza espejada
  rama_punta   punta de rama (termina cada rama)
  copa         punta del árbol (guía + ramitas), se imprime parada
  base         tocón con raíces
  estrella     opcional

Uso:
  python arbol.py stl            -> genera stl/*.stl
  python arbol.py layout 60 100  -> genera layouts (para el visor) y lista de piezas
  python arbol.py check          -> controla colisiones entre piezas encastradas
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from manifold3d import CrossSection, Manifold, OpType

# ----------------------------------------------------------------------------
# PARÁMETROS (mm / grados)
# ----------------------------------------------------------------------------
P = dict(
    CL=0.15,        # holgura por lado del encastre de ramas (subir a 0.2 si queda duro)
    CL_T=0.20,      # holgura radial del encastre tronco-tronco
    PW=6.0,         # ancho del enchufe
    PT=2.6,         # espesor del enchufe
    PC=0.6,         # chaflán del octógono
    PL=8.5,         # largo del enchufe
    FLOOR=0.8,      # piso bajo el túnel del zócalo (cada tramo sube esto)
    ROOF=1.0,       # techo sobre el túnel
    PITCH=52.5,     # largo útil de rama_ext / rama_y
    TIP_L=50.0,     # largo del eje de rama_punta
    TILT=20.0,      # inclinación hacia arriba de las ramas al salir del tronco
    DROOP=5.0,      # cada tramo encadenado baja la rama estos grados (caída natural)
    SEG_H=40.0,     # alto de un segmento de tronco
    TRUNK_R=10.0,   # radio del tronco
    MOUTH_R=18.5,   # radio donde nace la rama
    NSOCK=6,        # zócalos por segmento
    SOCK_Z0=4.0,    # altura del primer zócalo
    SOCK_DZ=6.5,    # separación vertical entre zócalos (espiral)
    SOCK_DA=137.508,  # giro entre zócalos consecutivos (ángulo áureo)
    TWIST=(6 * 137.508) % 360,  # giro entre segmentos: continúa la espiral áurea
    CORE_D=8.4,     # agujero pasante para varilla de 8 mm (opcional)
    SPIG_D=14.0,    # diámetro del encastre tronco-tronco
    SPIG_FLAT=5.8,  # distancia al plano de la "D"
    SPIG_H=9.0,     # alto del encastre tronco-tronco
    SIDE_X=12.5,    # posición del brote lateral en rama_y
    SIDE_ANG=38.0,  # ángulo del brote lateral
    SIDE_D=15.0,    # distancia del eje a la boca del zócalo lateral
    SIDE_DZ=2.4,    # el brote lateral va más alto para pasar por encima
    COPA_H=100.0,   # alto de la copa
    BASE_H=22.0,    # alto del tocón
)

NEEDLE = dict(r0=0.46, r1=0.22, h0=1.05, h1=0.75, step=1.6, ang=52.0)
OUT = Path(__file__).resolve().parent


# ----------------------------------------------------------------------------
# utilidades geométricas
# ----------------------------------------------------------------------------
def union(parts):
    parts = [p for p in parts if p is not None and not p.is_empty()]
    if not parts:
        return Manifold()
    return Manifold.batch_boolean(parts, OpType.Add)


def circ(cx, cy, r, z, n=8, rot=0.0):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False) + rot
    return np.stack([cx + r * np.cos(a), cy + r * np.sin(a), np.full(n, z)], 1)


def prism_seg(p0, p1, r0, r1, h0, h1, n=8):
    """Tramo ahusado apoyado en z=0 (techo inclinado): siempre imprimible plano."""
    pts = np.concatenate([
        circ(p0[0], p0[1], r0, 0.0, n), circ(p0[0], p0[1], r0, h0, n),
        circ(p1[0], p1[1], r1, 0.0, n), circ(p1[0], p1[1], r1, h1, n)])
    return Manifold.hull_points(pts)


def ball_pts(c, r, n=8):
    c = np.asarray(c, float)
    pts = [c + [0, 0, r], c - [0, 0, r]]
    for zz, rr in ((0.6 * r, 0.8 * r), (0, r), (-0.6 * r, 0.8 * r)):
        a = np.linspace(0, 2 * np.pi, n, endpoint=False)
        pts += list(np.stack([c[0] + rr * np.cos(a), c[1] + rr * np.sin(a), np.full(n, c[2] + zz)], 1))
    return np.array(pts)


def capsule(p0, p1, r0, r1, n=8):
    return Manifold.hull_points(np.concatenate([ball_pts(p0, r0, n), ball_pts(p1, r1, n)]))


def rot2(v, deg):
    a = math.radians(deg)
    return np.array([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])


def octagon_yz(w, t, c, zc):
    return [(-w / 2 + c, zc - t / 2), (w / 2 - c, zc - t / 2), (w / 2, zc - t / 2 + c), (w / 2, zc + t / 2 - c),
            (w / 2 - c, zc + t / 2), (-w / 2 + c, zc + t / 2), (-w / 2, zc + t / 2 - c), (-w / 2, zc - t / 2 + c)]


def oct_at_x(x, w, t, c, zc):
    return [(x, y, z) for y, z in octagon_yz(w, t, c, zc)]


# matrices 4x4 ---------------------------------------------------------------
def T(x=0, y=0, z=0):
    m = np.eye(4); m[:3, 3] = (x, y, z); return m


def Rz(deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    m = np.eye(4); m[0, 0], m[0, 1], m[1, 0], m[1, 1] = c, -s, s, c; return m


def Ry(deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    m = np.eye(4); m[0, 0], m[0, 2], m[2, 0], m[2, 2] = c, s, -s, c; return m


MIRROR_Y = np.diag([1.0, -1.0, 1.0, 1.0])


def apply(man, m):
    return man.transform(m[:3, :].tolist())


# ----------------------------------------------------------------------------
# encastre de ramas (octógono simétrico: la pieza entra también dada vuelta)
# ----------------------------------------------------------------------------
def plug():
    w, t, c, L = P["PW"], P["PT"], P["PC"], P["PL"]
    zc = t / 2
    pts = oct_at_x(1.5, w, t, c, zc) + oct_at_x(-(L - 1.0), w, t, c, zc) + \
        oct_at_x(-L, w - 1.0, t - 0.8, c * 0.6, zc)
    return Manifold.hull_points(np.array(pts))


def socket_cutter():
    """Hueco del zócalo, en el marco de la pieza hija (x<0 adentro)."""
    cl = P["CL"]
    w, t, c, L = P["PW"] + 2 * cl, P["PT"] + 2 * cl, P["PC"], P["PL"]
    zc = P["PT"] / 2
    pts = oct_at_x(-(L + 0.4), w, t, c, zc) + oct_at_x(-0.7, w, t, c, zc) + \
        oct_at_x(0.05, w + 1.0, t + 1.0, c + 0.3, zc) + oct_at_x(2.0, w + 1.0, t + 1.0, c + 0.3, zc)
    return Manifold.hull_points(np.array(pts))


def trunk_socket_cutter():
    """Igual que socket_cutter pero con techo a dos aguas a 45° (el tronco se imprime parado y
    el zócalo va inclinado): el enchufe apoya en los chaflanes, así que no queda juego."""
    cl = P["CL"]
    w, t, c, L = P["PW"] + 2 * cl, P["PT"] + 2 * cl, P["PC"], P["PL"]
    zc = P["PT"] / 2
    apex = zc + t / 2 - c + w / 2
    pts = oct_at_x(-(L + 0.4), w, t, c, zc) + oct_at_x(-0.7, w, t, c, zc) + \
        [(-(L + 0.4), 0, apex), (-0.7, 0, apex)] + \
        oct_at_x(0.05, w + 1.0, t + 1.0, c + 0.3, zc) + oct_at_x(2.0, w + 1.0, t + 1.0, c + 0.3, zc) + \
        [(0.05, 0, apex + 0.5), (2.0, 0, apex + 0.5)]
    return Manifold.hull_points(np.array(pts))


def child_main():
    """Marco de la pieza hija que sigue en línea recta."""
    return T(P["PITCH"], 0, P["FLOOR"]) @ Ry(P["DROOP"])


def child_side():
    """Marco del brote lateral de rama_y (lado +y)."""
    a = P["SIDE_ANG"]
    jx, d = P["SIDE_X"], P["SIDE_D"]
    mx = jx + d * math.cos(math.radians(a))
    my = d * math.sin(math.radians(a))
    return T(mx, my, P["FLOOR"] + P["SIDE_DZ"]) @ Rz(a)


def node_block(frame, extra_h=0.0, back=None):
    """Nudo macizo alrededor de un zócalo (marco de la hija), apoyado en z=0 del padre."""
    cl = P["CL"]
    w = P["PW"] + 2 * cl + 3.4
    top = P["PT"] + cl + P["ROOF"]  # en marco hija, sobre su z=0
    L = P["PL"] + 1.8
    back = back if back is not None else L + 6.0
    pts = []
    for x, ww, hh in ((0.0, w, top), (-L, w, top), (-back, 4.6, top - 1.2)):
        for y in (-ww / 2, -ww / 2 + 1.2, ww / 2 - 1.2, ww / 2):
            zt = hh if abs(y) < ww / 2 - 0.1 else hh - 1.0
            pts.append((x, y, zt))
            pts.append((x, y, 0.0))
    loc = np.array(pts)
    h = np.c_[loc, np.ones(len(loc))] @ frame.T
    h = h[:, :3]
    # bajar todo al piso del padre
    low = h.copy(); low[:, 2] = 0.0
    return Manifold.hull_points(np.concatenate([h, low]))


# ----------------------------------------------------------------------------
# follaje plano
# ----------------------------------------------------------------------------
def needle(p, d, ln, scale=1.0):
    q = p + d * ln
    return prism_seg(p, q, NEEDLE["r0"] * scale, NEEDLE["r1"] * scale, NEEDLE["h0"], NEEDLE["h1"], 6)


def polyline_at(pts, s):
    """punto y dirección a distancia s sobre una polilínea 2D."""
    for a, b in zip(pts[:-1], pts[1:]):
        L = np.linalg.norm(b - a)
        if s <= L:
            d = (b - a) / L
            return a + d * s, d
        s -= L
    d = (pts[-1] - pts[-2]); d /= np.linalg.norm(d)
    return pts[-1], d


def branchlet(base, axis_dir, side, ang, L, bend, nl=3.4, n_seg=4, nang=None):
    """Ramita lateral con agujas a ambos lados."""
    parts = []
    pts = [np.array(base, float)]
    d = rot2(axis_dir, side * ang)
    for i in range(n_seg):
        d = rot2(d, -side * bend / n_seg)
        pts.append(pts[-1] + d * (L / n_seg))
    pts = np.array(pts)
    for i in range(n_seg):
        f0, f1 = i / n_seg, (i + 1) / n_seg
        parts.append(prism_seg(pts[i], pts[i + 1], 1.0 - 0.5 * f0, 1.0 - 0.5 * f1,
                               1.95 - 0.8 * f0, 1.95 - 0.8 * f1, 8))
    s = 1.4
    while s < L - 0.6:
        p, dd = polyline_at(pts, s)
        f = s / L
        ln = nl * (1.0 - 0.3 * f)
        for sd in (-1, 1):
            parts.append(needle(p, rot2(dd, sd * (nang or NEEDLE["ang"])), ln))
        s += NEEDLE["step"]
    p, dd = pts[-1], (pts[-1] - pts[-2]) / np.linalg.norm(pts[-1] - pts[-2])
    for a, l in ((0, 2.8), (24, 2.4), (-24, 2.4)):
        parts.append(needle(p, rot2(dd, a), l * nl / 3.4))
    return parts


def rachis_needles(x0, x1, y=0.0, ln=3.6, skip=()):
    parts = []
    x = x0
    while x <= x1:
        if not any(a <= x <= b for a, b in skip):
            for sd in (-1, 1):
                parts.append(needle(np.array([x, y]), rot2(np.array([1.0, 0]), sd * 50), ln))
        x += NEEDLE["step"]
    return parts


def heel():
    """Transición enchufe -> eje (refuerzo)."""
    return prism_seg((0.0, 0.0), (5.0, 0.0), 3.4, 2.7, P["PT"] + 0.2, 2.8, 12)


def jitter(rng, a):
    return 1.0 + rng.uniform(-a, a)


def make_rama_ext(side_socket=False):
    rng = np.random.RandomState(7 if not side_socket else 11)
    pitch = P["PITCH"]
    parts = [plug(), heel()]
    # eje hasta el nudo
    parts.append(prism_seg((2.0, 0), (pitch - 10.0, 0), 2.7, 2.3, 2.8, 2.6, 12))
    cm = child_main()
    parts.append(node_block(cm))
    cuts = [apply(socket_cutter(), cm)]
    # ramitas en pares opuestos, separadas 10.5 mm (continúa el ritmo entre piezas)
    xs = [3.5 + 10.5 * k for k in range(5)]
    for i, x in enumerate(xs):
        for side in (-1, 1):
            if side_socket and side == 1 and i == 1:
                continue  # aquí nace el brote lateral
            L = 23.0 * jitter(rng, 0.08)
            parts += branchlet((x, 0.0), np.array([1.0, 0]), side, 56.0, L, 16.0, nl=3.9)
    parts += rachis_needles(1.8, pitch - 1.5, skip=[(pitch - 11.0, pitch)])
    if side_socket:
        cs = child_side()
        a = P["SIDE_ANG"]
        jx = P["SIDE_X"]
        # brazo que va desde el eje al nudo lateral
        mouth = cs[:2, 3]
        dirv = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        parts.append(prism_seg((jx - 2.0, 0.0), mouth - dirv * (P["PL"] + 2.0), 3.0, 2.8, 3.2, 3.8, 12))
        parts.append(node_block(cs, back=P["PL"] + 6.0))
        cuts.append(apply(socket_cutter(), cs))
    body = union(parts)
    return body - union(cuts)


def frond(L, rng, b_ang=54.0, n_ang=None, curve=1.6, rach_ang=48.0):
    """Ramillete de abeto (sin enchufe), apoyado en z=0, eje +x desde el origen."""
    parts = []
    k = L / 50.0
    xs = np.linspace(0, L, 7)
    ys = curve * (xs / L) ** 2
    pts = np.stack([xs, ys], 1)
    for i in range(len(pts) - 1):
        f0, f1 = i / (len(pts) - 1), (i + 1) / (len(pts) - 1)
        parts.append(prism_seg(pts[i], pts[i + 1], 2.7 - 1.9 * f0, 2.7 - 1.9 * f1,
                               2.8 - 1.5 * f0, 2.8 - 1.5 * f1, 10))
    # ramitas: largas en la base, cortas hacia la punta
    stations = [(3.5, 22.0), (14.0, 20.0), (24.5, 16.5), (33.5, 12.5), (40.5, 8.5), (45.5, 5.0)]
    for x, bl in stations:
        x, bl = x * k, bl * k
        if bl < 3.0:
            continue
        p, d = polyline_at(pts, x)
        for side in (-1, 1):
            parts += branchlet(p, d, side, b_ang, bl * jitter(rng, 0.08), 16.0,
                               nl=3.9 if bl > 9 else 3.0, nang=n_ang)
    # agujas del eje
    s = 1.8
    while s < L - 1.0:
        p, d = polyline_at(pts, s)
        f = s / L
        for sd in (-1, 1):
            parts.append(needle(p, rot2(d, sd * rach_ang), 3.6 * (1 - 0.35 * f)))
        s += NEEDLE["step"]
    # yema terminal
    p, d = pts[-1], (pts[-1] - pts[-2]) / np.linalg.norm(pts[-1] - pts[-2])
    for a, l in ((0, 3.2), (20, 2.8), (-20, 2.8), (40, 2.4), (-40, 2.4)):
        parts.append(needle(p, rot2(d, a), l))
    return parts


def make_rama_punta():
    rng = np.random.RandomState(3)
    return union([plug(), heel()] + frond(P["TIP_L"], rng))


# ----------------------------------------------------------------------------
# tronco, copa, base, estrella
# ----------------------------------------------------------------------------
def bark_section(r, n=28, amp=0.45):
    pts = []
    for i in range(n * 4):
        a = 2 * math.pi * i / (n * 4)
        k = (i % 4)
        rr = r + (amp if k in (1, 2) else -amp) * (0.7 + 0.3 * math.sin(7 * a))
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    return CrossSection([pts])


def d_shape(d, flat, rot_deg=0.0, n=64):
    r = d / 2
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = r * math.cos(a), r * math.sin(a)
        if x > flat:
            x = flat
        pts.append((x, y))
    cs = CrossSection([pts])
    return cs.rotate(rot_deg)


def spigot(z0, rot_deg=0.0):
    h = P["SPIG_H"]
    cs = d_shape(P["SPIG_D"], P["SPIG_FLAT"], rot_deg)
    s = cs.extrude(h - 1.0).translate((0, 0, z0))
    tip = cs.extrude(1.0, 0, 0.0, (0.88, 0.88)).translate((0, 0, z0 + h - 1.0))
    return s + tip


def spigot_socket_cutter(rot_deg=0.0):
    """Hueco en la parte inferior para recibir el encastre del segmento de abajo."""
    cl = P["CL_T"]
    d = P["SPIG_D"] + 2 * cl
    cs = d_shape(d, P["SPIG_FLAT"] + cl, rot_deg)
    depth = P["SPIG_H"] + 0.5
    hole = cs.extrude(depth).translate((0, 0, -0.01))
    # techo cónico a 45° (sin puentes)
    cone = Manifold.cylinder(d / 2 - P["CORE_D"] / 2 + 0.01, d / 2, P["CORE_D"] / 2, 48).translate((0, 0, depth - 0.01))
    # chaflán de entrada
    lead = Manifold.cylinder(0.8, d / 2 + 0.6, d / 2, 48).translate((0, 0, -0.01))
    return hole + cone + lead


def core():
    return Manifold.cylinder(1000, P["CORE_D"] / 2, P["CORE_D"] / 2, 32).translate((0, 0, -500))


def socket_frames_trunk():
    fr = []
    for k in range(P["NSOCK"]):
        phi = k * P["SOCK_DA"]
        z = P["SOCK_Z0"] + k * P["SOCK_DZ"]
        fr.append(Rz(phi) @ T(P["MOUTH_R"], 0, z) @ Ry(-P["TILT"]) @ T(0, 0, -P["PT"] / 2))
    return fr


def boss(frame):
    """Cuello de rama: ahusado y redondeado, con la panza a 45° (sin soportes)."""
    cl = P["CL"]
    zc = P["PT"] / 2
    depth = (P["MOUTH_R"] - P["TRUNK_R"] + 2.5) / math.cos(math.radians(P["TILT"]))
    loc = []
    for x, rx, rz in ((0.0, (P["PW"] + 2 * cl) / 2 + 1.7, (P["PT"] + 2 * cl) / 2 + 1.7),
                      (-depth * 0.55, (P["PW"] + 2 * cl) / 2 + 2.6, (P["PT"] + 2 * cl) / 2 + 2.8),
                      (-depth, (P["PW"] + 2 * cl) / 2 + 3.6, (P["PT"] + 2 * cl) / 2 + 4.0)):
        for i in range(20):
            a = 2 * math.pi * i / 20
            up = 2.6 if math.sin(a) > 0 else 0.0   # lugar para el techo a dos aguas
            loc.append((x, rx * math.cos(a), zc + (rz + up) * math.sin(a)))
    loc = np.array(loc)
    h = (np.c_[loc, np.ones(len(loc))] @ frame.T)[:, :3]
    # panza a 45° hasta el tronco
    phi = math.atan2(frame[1, 3], frame[0, 3])
    ur = np.array([math.cos(phi), math.sin(phi)])
    ut = np.array([-math.sin(phi), math.cos(phi)])
    mouth_low = h[:20][:, 2].min()
    drop = P["MOUTH_R"] - P["TRUNK_R"] + 1.0
    sup = []
    for t in np.linspace(-4.5, 4.5, 5):
        p = ur * (P["TRUNK_R"] - 1.0) + ut * t
        sup.append((p[0], p[1], mouth_low - drop - (abs(t) * 0.3)))
    return Manifold.hull_points(np.concatenate([h, np.array(sup)]))


def make_tronco():
    H = P["SEG_H"]
    body = bark_section(P["TRUNK_R"]).extrude(H, 8, 25.0)
    bosses = [boss(f) for f in socket_frames_trunk()]
    clip = Manifold.cylinder(H, 40, 40, 64)
    body = union([body] + bosses) ^ clip
    body = body + spigot(H, 0.0)
    cuts = [apply(trunk_socket_cutter(), f) for f in socket_frames_trunk()]
    cuts.append(spigot_socket_cutter(-P["TWIST"]))
    cuts.append(core())
    return body - union(cuts)


def make_copa():
    H = P["COPA_H"]
    rng = np.random.RandomState(5)
    parts = []
    # guía central ahusada
    stem_pts = [(0, 0, 0), (0, 0, 10), (0.3, 0.2, 45), (-0.2, 0.3, 75), (0, 0, H)]
    radii = [P["TRUNK_R"], 7.2, 5.0, 4.2, 3.0]
    parts.append(Manifold.cylinder(10, P["TRUNK_R"], 7.2, 32))
    for a, b, ra, rb in zip(stem_pts[1:-1], stem_pts[2:], radii[1:-1], radii[2:]):
        parts.append(Manifold.hull(Manifold.cylinder(0.1, ra, ra, 24).translate(a)
                                   + Manifold.cylinder(0.1, rb, rb, 24).translate((b[0], b[1], b[2] - 0.1))))
    # mini-ramilletes en espiral áurea, inclinados 50°: cada lámina queda a 40° de la
    # vertical y todos sus detalles "suben" (ningún ángulo en el plano supera 80°) -> sin soportes
    golden = 137.508
    n = 15
    elev = 50.0
    for i in range(n):
        f = i / (n - 1)
        z = 6 + f * (H - 30)
        L = (44.0 - 30.0 * f) * jitter(rng, 0.06)
        fr = union(frond(L, rng, b_ang=40.0, n_ang=38.0, curve=1.0, rach_ang=40.0))
        sr = float(np.interp(z, [s[2] for s in stem_pts], radii))
        m = Rz(i * golden) @ T(sr - 2.5, 0, z) @ Ry(-elev) @ T(0, 0, -1.2)
        parts.append(apply(fr, m))
    # agujas sobre la guía
    z = 3.0
    k = 0
    while z < H - 2:
        rr = np.interp(z, [s[2] for s in stem_pts], radii)
        for j in range(6):
            phi = math.radians(j * 60 + k * 30)
            u = np.array([math.cos(phi), math.sin(phi), 0])
            p = np.array([0, 0, z]) + u * (rr - 0.6)
            nd = u * math.cos(math.radians(55)) + np.array([0, 0, math.sin(math.radians(55))])
            parts.append(capsule(p, p + nd * (4.2 - 1.6 * z / H), 0.6, 0.28, 6))
        z += 2.4
        k += 1
    # brote terminal
    for j in range(5):
        phi = math.radians(j * 72)
        nd = np.array([math.cos(phi) * 0.5, math.sin(phi) * 0.5, 1.0])
        nd /= np.linalg.norm(nd)
        p = np.array([0, 0, H - 1.5]) + np.array([math.cos(phi), math.sin(phi), 0]) * 2.2
        parts.append(capsule(p, p + nd * 5.0, 0.7, 0.3, 6))
    body = union(parts)
    body = body ^ Manifold.cube((400, 400, 400)).translate((-200, -200, 0))
    cuts = [spigot_socket_cutter(-P["TWIST"]),
            Manifold.cylinder(26.0, P["CORE_D"] / 2, P["CORE_D"] / 2, 32).translate((0, 0, -0.01)),
            Manifold.cylinder(4.2, P["CORE_D"] / 2, 0.1, 32).translate((0, 0, 26.0 - 0.02)),
            # zócalo cuadrado para la estrella
            Manifold.cube((3.4, 3.4, 9.0), center=True).translate((0, 0, H - 4.4))]
    return body - union(cuts)


def make_base():
    """Tocón con raíces. Plano abajo; todo lo demás es techo inclinado (sin voladizos)."""
    rng = np.random.RandomState(9)
    H = P["BASE_H"]
    parts = [bark_section(13.0, 30, 0.6).extrude(H, 8, -20.0, (0.85, 0.85))]
    parts.append(Manifold.cylinder(5, 17.5, 13.2, 48))
    n = 5
    root_tips = []
    for i in range(n):
        phi = math.radians(i * 72 + 18 + rng.uniform(-12, 12))
        u = np.array([math.cos(phi), math.sin(phi)])
        v = np.array([-u[1], u[0]])
        bend = rng.uniform(-1, 1)
        reach = 66 * jitter(rng, 0.08)
        ts = np.linspace(0, 1, 6)
        pts = [u * (8 + (reach - 8) * t) + v * bend * 9 * t ** 1.6 for t in ts]
        hs = [H - 4, 12.5, 8.0, 5.5, 3.6, 2.2]
        rs = [8.5, 6.8, 5.4, 4.4, 3.4, 2.4]
        for k in range(len(pts) - 1):
            parts.append(prism_seg(pts[k], pts[k + 1], rs[k], rs[k + 1], hs[k], hs[k + 1], 16))
        root_tips.append(tuple(u * (reach * 0.62) + v * bend * 9 * 0.62 ** 1.6))
        # raicilla lateral
        mid = pts[3]
        w = rot2(u, (45 + rng.uniform(-10, 10)) * (1 if i % 2 else -1))
        parts.append(prism_seg(mid, mid + w * 20, 3.0, 1.6, 5.0, 2.0, 10))
    body = union(parts)
    body = body + spigot(H, -P["TWIST"])  # orientada para el primer segmento (giro 0)
    # agujeros avellanados en las raíces para atornillar a una tabla (árboles grandes)
    holes = [core()]
    for (hx, hy) in root_tips:
        holes.append(Manifold.cylinder(40, 2.1, 2.1, 20).translate((hx, hy, -1)))
        holes.append(Manifold.cylinder(3.0, 2.1, 5.2, 24).translate((hx, hy, 2.2)))
        holes.append(Manifold.cylinder(30, 5.2, 5.2, 24).translate((hx, hy, 5.19)))
    return body - union(holes)


def make_estrella():
    Ro, Ri, hc, ht = 22.0, 9.0, 5.5, 1.6
    parts = []
    for i in range(5):
        a = math.radians(90 + i * 72)
        tip = (Ro * math.cos(a), Ro * math.sin(a))
        for s in (-1, 1):
            b = a + s * math.radians(36)
            inn = (Ri * math.cos(b), Ri * math.sin(b))
            pts = [(0, 0, 0), (0, 0, hc), (tip[0], tip[1], 0), (tip[0], tip[1], ht),
                   (inn[0], inn[1], 0), (inn[0], inn[1], (hc + ht) / 2 - 0.4)]
            parts.append(Manifold.hull_points(np.array(pts)))
    star = union(parts)
    # espiga cuadrada hacia abajo, entre las dos puntas inferiores
    y0 = -Ri - 16.2  # espiga de 20 mm: 8.5 entran en la copa
    peg = Manifold.cube((3.0, -y0 - Ri + 3.0, 3.0)).translate((-1.5, y0, 0))
    peg = peg + Manifold.hull_points(np.array([(-1.5, y0, 0), (1.5, y0, 0),
                                               (-1.0, y0 - 0.8, 0), (1.0, y0 - 0.8, 0),
                                               (-1.5, y0, 3), (1.5, y0, 3),
                                               (-1.0, y0 - 0.8, 2.2), (1.0, y0 - 0.8, 2.2)]))
    return star + peg


# ----------------------------------------------------------------------------
PARTS = {
    "tronco": make_tronco,
    "rama_ext": lambda: make_rama_ext(False),
    "rama_y": lambda: make_rama_ext(True),
    "rama_punta": make_rama_punta,
    "copa": make_copa,
    "base": make_base,
    "estrella": make_estrella,
}


def to_trimesh(man):
    import trimesh
    m = man.to_mesh()
    return trimesh.Trimesh(np.asarray(m.vert_properties)[:, :3], np.asarray(m.tri_verts), process=False)


_cache = {}


def get_part(name):
    if name not in _cache:
        if name == "rama_y_espejo":
            _cache[name] = get_part("rama_y").mirror((0, 1, 0))
        else:
            _cache[name] = PARTS[name]()
    return _cache[name]


def cmd_stl(names=None):
    d = OUT / "stl"
    d.mkdir(exist_ok=True)
    for n in (names or list(PARTS) + ["rama_y_espejo"]):
        man = get_part(n)
        tm = to_trimesh(man)
        tm.export(d / f"{n}.stl")
        bb = man.bounding_box()
        print(f"{n:14s} tris={man.num_tri():7d} vol={man.volume() / 1000:6.2f} cm3 "
              f"bbox={bb[3] - bb[0]:.1f} x {bb[4] - bb[1]:.1f} x {bb[5] - bb[2]:.1f} mm  genus={man.genus()}")


# ----------------------------------------------------------------------------
# ARMADO: qué pieza va dónde para una altura dada
# ----------------------------------------------------------------------------
STAR_H = 33.0
SLOPE = 0.30  # radio que gana el árbol por cada mm que se baja


def n_segments(height_mm):
    return max(0, int(round((height_mm - P["BASE_H"] - P["COPA_H"] - STAR_H) / P["SEG_H"])))


def frac(x):
    return x - math.floor(x)


def bough_recipe(seg_from_top, k):
    """Receta de la rama del zócalo k (0..5) del segmento seg_from_top (1 = el de arriba).
    Depende sólo de la distancia a la punta: la misma tabla sirve para cualquier altura.
    Devuelve una lista de pasos desde el tronco hacia afuera:
      "E" tramo, "P" punta, ("Y", lado, receta_lateral) bifurcación (lado +1 = rama_y, -1 = espejo)."""
    ct = math.cos(math.radians(P["TILT"]))
    drop = (seg_from_top - 1) * P["SEG_H"] + (P["NSOCK"] - 1 - k) * P["SOCK_DZ"]
    jit = (frac(k * 0.618 + seg_from_top * 0.382) - 0.5) * 0.8
    n = max(0, int(round(SLOPE * drop / (P["PITCH"] * ct) + jit)))
    return _recipe(n, 0, k + seg_from_top)


def _recipe(n, depth, salt):
    steps = []
    for i in range(n):
        remaining = n - i - 1
        fork = (depth == 0 and remaining >= 1 and (i == 1 or (i == 3 and n >= 5))) or \
               (depth == 1 and remaining >= 3 and i == 1)
        if fork:
            side = 1 if (salt + i + depth) % 2 == 0 else -1
            side_n = max(0, int(round(remaining * 0.5)))
            steps.append(("Y", side, _recipe(side_n, depth + 1, salt + 1)))
        else:
            steps.append("E")
    steps.append("P")
    return steps


def recipe_str(r):
    out = []
    for st in r:
        if isinstance(st, tuple):
            out.append(("Y" if st[1] > 0 else "Ye") + "[" + recipe_str(st[2]) + "]")
        else:
            out.append(st)
    return " ".join(out)


def grow(frame, recipe, out):
    for st in recipe:
        if st == "P":
            out.append(("rama_punta", frame))
        elif st == "E":
            out.append(("rama_ext", frame))
            frame = frame @ child_main()
        else:
            _, side, sub = st
            cs = child_side()
            if side < 0:
                cs = MIRROR_Y @ cs @ MIRROR_Y
            out.append(("rama_y" if side > 0 else "rama_y_espejo", frame))
            grow(frame @ cs, sub, out)
            frame = frame @ child_main()


def plan_tree(height_mm):
    n_seg = n_segments(height_mm)
    out = [("base", np.eye(4))]
    z0b = P["BASE_H"]
    for s in range(n_seg):
        seg_tf = T(0, 0, z0b + s * P["SEG_H"]) @ Rz(s * P["TWIST"])
        out.append(("tronco", seg_tf))
        for k, f in enumerate(socket_frames_trunk()):
            grow(seg_tf @ f, bough_recipe(n_seg - s, k), out)
    zc = z0b + n_seg * P["SEG_H"]
    out.append(("copa", T(0, 0, zc) @ Rz(n_seg * P["TWIST"])))
    rs = n_seg * P["TWIST"]
    rs = rs - 90.0 * round(rs / 90.0)  # la espiga es cuadrada: de las 4 posiciones, la que mira al frente
    out.append(("estrella", T(0, 0, zc + P["COPA_H"] - 7.0 + 26.0) @ Rz(rs) @
                np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]]) @ T(0, 0, -1.5)))
    return out, n_seg


def cmd_visor():
    """Exporta mallas livianas + parámetros para el visor web (visor/)."""
    import base64
    stats, blobs = {}, {}
    for n in list(PARTS) + ["rama_y_espejo"]:
        man = get_part(n)
        lite = man.simplify(0.08) if n != "estrella" else man
        m = lite.to_mesh()
        v = np.asarray(m.vert_properties)[:, :3].astype(np.float32)
        f = np.asarray(m.tri_verts).astype(np.uint32)
        hdr = np.array([len(v), len(f)], np.uint32)
        blobs[n] = base64.b64encode(hdr.tobytes() + v.tobytes() + f.tobytes()).decode()
        bb = man.bounding_box()
        stats[n] = dict(gramos=round(man.volume() / 1000 * 1.24, 2), tris=int(len(f)),
                        caja=[round(bb[3] - bb[0], 1), round(bb[4] - bb[1], 1), round(bb[5] - bb[2], 1)])
    star_base = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]]) @ T(0, 0, -1.5)
    modelo = dict(
        P={k: v for k, v in P.items()}, SLOPE=SLOPE, STAR_H=STAR_H,
        socket_frames=[f.T.flatten().tolist() for f in socket_frames_trunk()],
        child_main=child_main().T.flatten().tolist(),
        child_side=child_side().T.flatten().tolist(),
        star_local=star_base.T.flatten().tolist(),
        piezas=stats,
    )
    (OUT / "visor" / "modelo.json").write_text(json.dumps(modelo))
    (OUT / "visor" / "mallas.json").write_text(json.dumps(blobs))
    for n, st in stats.items():
        print(n, st)


def cmd_tabla(max_seg=32):
    """Tabla universal de armado."""
    lines = []
    tot = {}
    for st in range(1, max_seg + 1):
        rs = [bough_recipe(st, k) for k in range(P["NSOCK"])]
        cnt = {}
        for r in rs:
            tmp = []
            grow(np.eye(4), r, tmp)
            for n, _ in tmp:
                cnt[n] = cnt.get(n, 0) + 1
        lines.append((st, [recipe_str(r) for r in rs], cnt))
    return lines


def overhang_report(names=None):
    """Área de caras que miran hacia abajo con más de 45° de voladizo (fuera de la cama)."""
    for n in (names or list(PARTS)):
        m = get_part(n).to_mesh()
        v = np.asarray(m.vert_properties)[:, :3]
        f = np.asarray(m.tri_verts)
        a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
        nn = np.cross(b - a, c - a)
        area = np.linalg.norm(nn, axis=1) / 2
        nz = nn[:, 2] / np.maximum(np.linalg.norm(nn, axis=1), 1e-12)
        zc = (a[:, 2] + b[:, 2] + c[:, 2]) / 3
        bad = (nz < -0.75) & (zc > 0.25)
        flat = bad & (nz < -0.99)
        print(f"{n:12s} voladizo>45°: {area[bad].sum():7.1f} mm2  (horizontal/puente: {area[flat].sum():6.1f} mm2)")


_hv = {}


def hull_vertices(n):
    if n not in _hv:
        _hv[n] = np.asarray(Manifold.hull(get_part(n)).to_mesh().vert_properties)[:, :3]
    return _hv[n]


def cmd_layout(heights):
    layouts = {}
    for h in heights:
        out, n_seg = plan_tree(h)
        counts = {}
        for n, _ in out:
            counts[n] = counts.get(n, 0) + 1
        pts = []
        for n, m in out:
            hv = hull_vertices(n)
            pts.append(hv @ m[:3, :3].T + m[:3, 3])
        pts = np.concatenate(pts)
        size = dict(alto=float(pts[:, 2].max()), ancho=float(2 * np.hypot(pts[:, 0], pts[:, 1]).max()))
        grams = sum(get_part(n).volume() / 1000 * 1.24 * c for n, c in counts.items())
        size["gramos"] = round(grams)
        layouts[str(int(h))] = dict(segments=n_seg, counts=counts, size=size,
                               items=[[n, [round(v, 4) for v in m.T.flatten().tolist()]] for n, m in out])
        print(f"objetivo {h:5.0f} mm -> {n_seg} troncos, alto {size['alto']:.0f} mm, ancho {size['ancho']:.0f} mm, {size['gramos']} g PLA: {counts}")
    return layouts


# ----------------------------------------------------------------------------
# CONTROL de colisiones entre piezas encastradas
# ----------------------------------------------------------------------------
def placed(name, m):
    return apply(get_part(name), m)


def overlap(a, b):
    return (a ^ b).volume()


def cmd_check():
    tests = []
    ext, y, ym, tip = "rama_ext", "rama_y", "rama_y_espejo", "rama_punta"
    cm, cs = child_main(), child_side()
    tests.append(("ext + ext", (ext, np.eye(4)), (ext, cm)))
    tests.append(("ext + punta", (ext, np.eye(4)), (tip, cm)))
    tests.append(("ext + y", (ext, np.eye(4)), (y, cm)))
    tests.append(("y + punta (lateral)", (y, np.eye(4)), (tip, cs)))
    tests.append(("y + ext (lateral)", (y, np.eye(4)), (ext, cs)))
    tests.append(("y + ext (recto)", (y, np.eye(4)), (ext, cm)))
    tests.append(("y: recto vs lateral (ext/ext)", (ext, cm), (ext, cs)))
    tests.append(("y: recto vs lateral (punta/punta)", (tip, cm), (tip, cs)))
    tests.append(("y: recto y vs lateral ext", (y, cm), (ext, cs)))
    tests.append(("y: lat.hijo vs recto nieto", (ext, cs), (ext, cm @ cm)))
    for k, f in enumerate(socket_frames_trunk()):
        tests.append((f"tronco + ext zócalo {k}", ("tronco", np.eye(4)), (ext, f)))
    fr = socket_frames_trunk()
    for i in range(len(fr)):
        for j in range(i + 1, len(fr)):
            tests.append((f"ext zócalo {i} vs {j}", (ext, fr[i]), (ext, fr[j])))
    nxt = T(0, 0, P["SEG_H"]) @ Rz(P["TWIST"])
    for i in range(len(fr)):
        for j in range(len(fr)):
            tests.append((f"zócalo {i} vs seg+1 zócalo {j}", (y, fr[i]), (y, nxt @ fr[j])))
    bad = 0
    for name, (a, ma), (b, mb) in tests:
        v = overlap(placed(a, ma), placed(b, mb))
        flag = "OK " if v < 0.5 else "XX "
        if v >= 0.5:
            bad += 1
        print(f"{flag}{name:38s} solape {v:8.2f} mm3")
    # el enchufe entra en el zócalo: solape de enchufe con la pieza madre debe ser 0
    v = overlap(placed(ext, np.eye(4)), apply(plug(), cm))
    print(f"{'OK ' if v < 0.05 else 'XX '}{'enchufe dentro del zócalo ext':38s} solape {v:8.3f} mm3")
    v = overlap(placed("tronco", np.eye(4)), apply(plug(), fr[0]))
    print(f"{'OK ' if v < 0.05 else 'XX '}{'enchufe dentro del zócalo tronco':38s} solape {v:8.3f} mm3")
    print("colisiones:", bad)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "stl"
    if cmd == "stl":
        cmd_stl(sys.argv[2:] or None)
    elif cmd == "check":
        cmd_check()
    elif cmd == "visor":
        cmd_visor()
    elif cmd == "tabla":
        for st, rs, cnt in cmd_tabla():
            print(st, " | ".join(rs), cnt)
    elif cmd == "overhang":
        overhang_report(sys.argv[2:] or None)
    elif cmd == "layout":
        hs = [float(x) for x in sys.argv[2:]] or [200, 350, 600, 1000, 1400]
        L = cmd_layout(hs)
        (OUT / "visor").mkdir(exist_ok=True)
        (OUT / "visor" / "layouts.json").write_text(json.dumps(L))
