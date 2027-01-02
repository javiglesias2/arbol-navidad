#!/usr/bin/env python3
"""
Bosque modular para impresión FDM: todas las especies, un solo sistema de encastres.

Uso:
  python bosque.py stl [pieza ...]        genera stl/*.stl (todas las piezas, o las que se nombren)
  python bosque.py check [especie] [cm]   arma el árbol completo y busca choques entre piezas
  python bosque.py overhang [pieza ...]   voladizos de más de 45° e islas sin apoyo
  python bosque.py visor                  regenera los datos del visor web
  python bosque.py armado                 regenera ARMADO.md

Cada especie define: sus piezas, dónde están los zócalos de cada una, la receta de las ramas de
cada tramo contando desde la copa, y qué combinaciones de tramos forman árboles de cada altura.
"""
import base64
import json
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from manifold3d import Manifold

import arbol as A
import pehuen as PE
import pehuen_joven as PJ
import rauli as RA
from arbol import MIRROR_Y, P, Ry, Rz, T, apply

OUT = Path(__file__).resolve().parent
I4 = np.eye(4)
STAR_LOCAL = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]]) @ T(0, 0, -1.5)

PARTS = dict(A.PARTS)
PARTS["rama_y_espejo"] = lambda: get_part("rama_y").mirror((0, 1, 0))
PARTS.update(PE.PARTS)
PARTS.update(PJ.PARTS)
PARTS.update(RA.PARTS)

_cache = {}


def get_part(n):
    if n not in _cache:
        _cache[n] = PARTS[n]()
    return _cache[n]


# ----------------------------------------------------------------------------
# especies
# ----------------------------------------------------------------------------
def fir_node(r):
    """Receta del abeto (lista de pasos) -> árbol de piezas [pieza, [[zócalo, hijo], ...]]."""
    st = r[0]
    if st == "P":
        return ["rama_punta", []]
    if st == "E":
        return ["rama_ext", [["m", fir_node(r[1:])]]]
    return ["rama_y" if st[1] > 0 else "rama_y_espejo", [["s", fir_node(st[2])], ["m", fir_node(r[1:])]]]


BASE = dict(H=P["BASE_H"], tw=0.0, male=-P["TWIST"], frames=[])

ESPECIES = {
    "abeto": dict(
        nombre="Abeto", cientifico="Abies", unidad="Segmento",
        resumen="El árbol de Navidad clásico: cónico, tupido y con ramas hasta el suelo.",
        piezas={"base": ("Base (tocón)", "", 0x6e4a2e), "tronco": ("Tronco con 6 zócalos", "", 0x6e4a2e),
                "rama_ext": ("Tramo de rama", "E", 0x2f6b3d), "rama_y": ("Bifurcación", "Y", 0x2a6439),
                "rama_y_espejo": ("Bifurcación espejada", "Y'", 0x2a6439), "rama_punta": ("Punta de rama", "P", 0x37784a),
                "copa": ("Copa", "", 0x2e6a40), "estrella": ("Estrella (opcional)", "", 0xd8a53a)},
        tronco={"base": BASE,
                "tronco": dict(H=P["SEG_H"], tw=P["TWIST"], male=0.0, frames=A.socket_frames_trunk()),
                "copa": dict(H=P["COPA_H"], tw=P["TWIST"], male=0.0, frames=[])},
        verde="tronco", liso=None, copa="copa",
        zocalos={"rama_ext": {"m": A.child_main()},
                 "rama_y": {"m": A.child_main(), "s": A.child_side()},
                 "rama_y_espejo": {"m": A.child_main(), "s": MIRROR_Y @ A.child_side() @ MIRROR_Y}},
        ramas=lambda t: [fir_node(A.bough_recipe(t, k)) for k in range(P["NSOCK"])],
        config=[(0, list(range(1, n + 1))) for n in range(0, 34)],
        presets=[160, 350, 600, 1000, 1400], inicial=600,
    ),
    "pehuen": dict(
        nombre="Pehuén adulto", cientifico="Araucaria araucana", unidad="Verticilo",
        resumen="La araucaria de Moquehue cuando ya es grande: tronco desnudo con corteza en placas y copa de paraguas, con las ramas en coronas de cinco que se curvan hacia el cielo.",
        piezas={"base": ("Base (tocón)", "", 0x7b7067), "pehuen_tronco": ("Tronco desnudo", "", 0x857a70),
                "pehuen_verticilo": ("Tronco con corona de 5 zócalos", "", 0x857a70),
                "pehuen_rama": ("Tramo de rama", "E", 0x3f6b3c), "pehuen_horqueta": ("Horqueta de 3 salidas", "H", 0x3a6438),
                "pehuen_punta": ("Punta de rama", "P", 0x4b7a43), "pehuen_pina": ("Piña con piñones (opcional)", "N", 0x9a6a35),
                "pehuen_copa": ("Copa", "", 0x44723f), "estrella": ("Estrella (opcional)", "", 0xd8a53a)},
        tronco={"base": BASE,
                "pehuen_tronco": dict(H=PE.Q["LISO_H"], tw=PE.Q["TW"], male=0.0, frames=[]),
                "pehuen_verticilo": dict(H=PE.Q["WHORL_H"], tw=PE.Q["TW"], male=0.0, frames=PE.whorl_frames()),
                "pehuen_copa": dict(H=PE.Q["COPA_H"], tw=PE.Q["TW"], male=0.0, frames=[])},
        verde="pehuen_verticilo", liso="pehuen_tronco", copa="pehuen_copa",
        zocalos={"pehuen_rama": {"m": PE.child_main()},
                 "pehuen_horqueta": {"m": PE.child_main(), "i": PE.child_side(1), "d": PE.child_side(-1)}},
        local={"pehuen_pina": PE.PINA_LOCAL},
        ramas=PE.boughs,
        config=[(0, []), (1, []), (1, [1]), (1, [1, 2])] +
               [(b, list(range(1, c + 1))) for c in range(3, 20) for b in (round(0.8 * c), round(0.8 * c) + 1)],
        presets=[150, 300, 500, 800, 1200], inicial=500,
    ),
    "pehuen_joven": dict(
        nombre="Pehuén joven", cientifico="Araucaria araucana", unidad="Piso",
        resumen="La misma araucaria antes de perder las ramas de abajo: un cono desde el suelo, con el tronco verde a la vista entre piso y piso y las puntas dobladas hacia el cielo.",
        nota="Las puntas curvas van con la curva hacia arriba; los tramos y las horquetas, con la cara plana hacia abajo.",
        piezas={"base": ("Base (tocón)", "", 0x7b7067), "pehuen_joven_tronco": ("Tronco con hojas y 5 zócalos", "", 0x6f7a3f),
                "pehuen_joven_rama": ("Tramo de rama", "B", 0x64853a), "pehuen_horqueta": ("Horqueta de 3 salidas", "H", 0x5f8038),
                "pehuen_joven_punta": ("Punta curva", "C", 0x789a45), "pehuen_joven_copa": ("Copa", "", 0x6f9040),
                "estrella": ("Estrella (opcional)", "", 0xd8a53a)},
        tronco={"base": BASE,
                "pehuen_joven_tronco": dict(H=PJ.Q["SEG_H"], tw=PJ.Q["TW"], male=0.0, frames=PJ.whorl_frames()),
                "pehuen_joven_copa": dict(H=PJ.Q["COPA_H"], tw=PJ.Q["TW"], male=0.0, frames=[])},
        verde="pehuen_joven_tronco", liso=None, copa="pehuen_joven_copa",
        zocalos={"pehuen_joven_rama": {"m": PJ.child_main()},
                 "pehuen_horqueta": {"m": PE.child_main(), "i": PE.child_side(1), "d": PE.child_side(-1)}},
        local={"pehuen_joven_punta": PJ.PUNTA_LOCAL},
        ramas=PJ.boughs,
        config=[(0, list(range(1, n + 1))) for n in range(0, 26)],
        presets=[150, 320, 500, 800, 1200], inicial=500,
    ),
    "rauli": dict(
        nombre="Raulí", cientifico="Nothofagus alpina", unidad="Segmento",
        resumen="El árbol del lago Lácar, en San Martín de los Andes: tronco recto, copa ovalada y hojas anchas con las nervaduras marcadas. Se imprime en verde o, para el otoño, en rojo.",
        piezas={"base": ("Base (tocón)", "", 0x6f665c), "tronco_liso": ("Tronco liso", "", 0x776d62),
                "tronco": ("Tronco con 6 zócalos", "", 0x776d62),
                "rauli_rama": ("Tramo de rama", "E", 0x4f8a3a), "rauli_rama_y": ("Bifurcación", "Y", 0x4a8437),
                "rauli_rama_y_espejo": ("Bifurcación espejada", "Y'", 0x4a8437),
                "rauli_punta": ("Punta de rama", "P", 0x5d9a43), "rauli_copa": ("Copa", "", 0x569140),
                "estrella": ("Estrella (opcional)", "", 0xd8a53a)},
        otono={"rauli_rama": 0xb5421c, "rauli_rama_y": 0xa83a1c, "rauli_rama_y_espejo": 0xa83a1c,
               "rauli_punta": 0xcc5a1e, "rauli_copa": 0xc65320},
        tronco={"base": BASE,
                "tronco_liso": dict(H=P["SEG_H"], tw=P["TWIST"], male=0.0, frames=[]),
                "tronco": dict(H=P["SEG_H"], tw=P["TWIST"], male=0.0, frames=A.socket_frames_trunk()),
                "rauli_copa": dict(H=RA.Q["COPA_H"], tw=P["TWIST"], male=0.0, frames=[])},
        verde="tronco", liso="tronco_liso", copa="rauli_copa",
        zocalos=RA.ZOCALOS, ramas=RA.boughs,
        config=[(0, []), (1, []), (1, [1])] + [(max(1, round(0.5 * c)), RA.rows(c)) for c in range(2, 21)],
        presets=[150, 320, 550, 900, 1300], inicial=550,
    ),
}


# ----------------------------------------------------------------------------
# armado: de la configuración a la posición de cada pieza
# ----------------------------------------------------------------------------
def place(sp, node, frame, out):
    n, kids = node
    out.append((n, frame @ sp.get("local", {}).get(n, I4)))
    for s, kid in kids:
        place(sp, kid, frame @ sp["zocalos"][n][s], out)


def stack(sp, cfg):
    liso, filas = cfg
    return [("base", None)] + [(sp["liso"], None)] * liso + [(sp["verde"], t) for t in reversed(filas)] + [(sp["copa"], None)]


def plan(sp, cfg, star=True):
    out, F, rot = [], I4, 0.0
    for name, t in stack(sp, cfg):
        d = sp["tronco"][name]
        F = F @ Rz(d["tw"]); rot += d["tw"]
        out.append((name, F))
        if t:
            for f, nd in zip(d["frames"], sp["ramas"](t)):
                place(sp, nd, F @ f, out)
        if name != sp["copa"]:
            F = F @ T(0, 0, d["H"]) @ Rz(d["male"]); rot += d["male"]
    if star:
        rs = rot - 90.0 * round(rot / 90.0)   # la espiga es cuadrada: se elige la posición que mira al frente
        out.append(("estrella", T(0, 0, F[2, 3] + sp["tronco"][sp["copa"]]["H"] + 19.0) @ Rz(rs) @ STAR_LOCAL))
    return out


def node_str(sp, nd):
    n, kids = nd
    s = sp["piezas"][n][1]
    side = [node_str(sp, k) for z, k in kids if z != "m"]
    main = [node_str(sp, k) for z, k in kids if z == "m"]
    return s + (f"[{' · '.join(side)}]" if side else "") + (" " + main[0] if main else "")


_hv = {}


def hull_v(n):
    if n not in _hv:
        _hv[n] = np.asarray(Manifold.hull(get_part(n)).to_mesh().vert_properties)[:, :3]
    return _hv[n]


def measure(sp, cfg):
    out = plan(sp, cfg)
    pts = np.concatenate([hull_v(n) @ m[:3, :3].T + m[:3, 3] for n, m in out])
    cnt = {}
    for n, _ in out:
        cnt[n] = cnt.get(n, 0) + 1
    return dict(alto=round(float(pts[:, 2].max())), ancho=round(2 * float(np.hypot(pts[:, 0], pts[:, 1]).max())),
                gramos=round(sum(grams(n) * c for n, c in cnt.items())), piezas=cnt)


def grams(n):
    return get_part(n).volume() / 1000 * 1.24


def configs(sp):
    """Configuraciones ordenadas por altura, con sus medidas."""
    res = [dict(liso=c[0], filas=c[1], **measure(sp, c)) for c in sp["config"]]
    return sorted(res, key=lambda r: r["alto"])


# ----------------------------------------------------------------------------
# comandos
# ----------------------------------------------------------------------------
def cmd_stl(names):
    import trimesh
    d = OUT / "stl"
    d.mkdir(exist_ok=True)
    for n in names or PARTS:
        man = get_part(n)
        m = man.to_mesh()
        trimesh.Trimesh(np.asarray(m.vert_properties)[:, :3], np.asarray(m.tri_verts), process=False).export(d / f"{n}.stl")
        bb = man.bounding_box()
        print(f"{n:18s} tris={man.num_tri():7d} vol={man.volume() / 1000:6.2f} cm3 cuerpos={len(man.decompose())} "
              f"caja={bb[3] - bb[0]:.1f} x {bb[4] - bb[1]:.1f} x {bb[5] - bb[2]:.1f} mm")


def check_tree(job):
    """Arma el árbol entero y mide el solape real de cada par de piezas cercanas."""
    key, cm = job
    sp = ESPECIES[key]
    cfg = min(sp["config"], key=lambda c: abs(rough_height(sp, c) - cm * 10))
    out = plan(sp, cfg)
    mans = [apply(get_part(n), m) for n, m in out]
    bb = np.array([m.bounding_box() for m in mans])
    worst, pairs = {}, 0
    for i in range(len(mans)):
        near = np.where(np.all(bb[i, :3] < bb[i + 1:, 3:], 1) & np.all(bb[i + 1:, :3] < bb[i, 3:], 1))[0] + i + 1
        for j in near:
            pairs += 1
            v = (mans[i] ^ mans[j]).volume()
            if v > 0.05:
                k = tuple(sorted((out[i][0], out[j][0])))
                c, mx, w = worst.get(k, (0, 0.0, None))
                worst[k] = (c + 1, max(mx, v), (i, int(j)) if v > mx else w)
    txt = [f"{key} ~{rough_height(sp, cfg) / 10:.0f} cm: {len(out)} piezas, {pairs} pares revisados, "
           f"{sum(w[0] for w in worst.values())} con solape"]
    txt += [f"   {k[0]} / {k[1]}: {c} veces, máximo {mx:.2f} mm3 (piezas {w[0]} y {w[1]})" for k, (c, mx, w) in sorted(worst.items(), key=lambda x: -x[1][1])]
    return len(worst), "\n".join(txt)


def rough_height(sp, cfg):
    return sum(sp["tronco"][n]["H"] for n, _ in stack(sp, cfg)) + A.STAR_H


def cmd_check(species, cms):
    bad = 0
    with Pool(min(4, os.cpu_count() or 1)) as pool:
        for n, txt in pool.imap(check_tree, [(k, c) for k in species for c in cms]):
            print(txt, flush=True)
            bad += n
    return bad


def islands(man, step=0.2, amin=0.05):
    """Regiones que arrancan en el aire: capas sin nada debajo."""
    bb = man.bounding_box()
    prev, found = None, []
    for z in np.arange(bb[2] + step / 2, bb[5], step):
        cur = man.slice(float(z))
        if prev is not None:
            for c in cur.decompose():
                if c.area() > amin and (c ^ prev).area() < 1e-4:
                    b = c.bounds()
                    found.append((round(float(z), 1), round((b[0] + b[2]) / 2, 1), round((b[1] + b[3]) / 2, 1), round(c.area(), 2)))
        prev = cur
    return found


def overhang_line(n):
    man = get_part(n)
    m = man.to_mesh()
    v = np.asarray(m.vert_properties)[:, :3]
    a, b, c = (v[np.asarray(m.tri_verts)[:, i]] for i in range(3))
    nn = np.cross(b - a, c - a)
    ln = np.linalg.norm(nn, axis=1)
    nz = nn[:, 2] / np.maximum(ln, 1e-12)
    zc = (a[:, 2] + b[:, 2] + c[:, 2]) / 3
    bad = (nz < -0.75) & (zc > 0.25)
    flat = bad & (nz < -0.99)
    isl = islands(man)
    return (f"{n:18s} voladizo>45°: {ln[bad].sum() / 2:7.1f} mm2 (horizontal: {ln[flat].sum() / 2:6.1f})  "
            f"islas: {len(isl)}" + (f" {isl[:4]}" if isl else ""))


def cmd_overhang(names):
    with Pool(min(6, os.cpu_count() or 1)) as pool:
        for line in pool.imap(overhang_line, names or list(PARTS)):
            print(line, flush=True)


def flat16(m):
    return [round(float(x), 5) for x in np.asarray(m).T.flatten()]


def cmd_visor():
    d = OUT / "visor"
    (d / "mallas").mkdir(parents=True, exist_ok=True)
    used, data = [], {}
    for key, sp in ESPECIES.items():
        cf = configs(sp)
        rows = sorted({t for c in cf for t in c["filas"]})
        filas = {t: sp["ramas"](t) for t in rows}
        data[key] = dict(
            {k: sp[k] for k in ("nombre", "cientifico", "resumen", "unidad", "verde", "liso", "copa", "presets", "inicial")},
            otono=sp.get("otono"), nota=sp.get("nota"),
            piezas={n: dict(nombre=v[0], letra=v[1], color=v[2]) for n, v in sp["piezas"].items()},
            tronco={n: dict(H=v["H"], tw=v["tw"], male=v["male"], zocalos=[flat16(f) for f in v["frames"]])
                    for n, v in sp["tronco"].items()},
            zocalos={n: {s: flat16(f) for s, f in z.items()} for n, z in sp["zocalos"].items()},
            local={n: flat16(m) for n, m in sp.get("local", {}).items()},
            filas=filas, textos={t: [node_str(sp, nd) for nd in f] for t, f in filas.items()},
            config=[{k: c[k] for k in ("liso", "filas", "alto", "ancho", "gramos", "piezas")} for c in cf])
        used += [n for n in sp["piezas"] if n not in used]
    stats = {}
    for n in used:
        man = get_part(n)
        m = (man if n == "estrella" else man.simplify(0.08)).to_mesh()
        v = np.asarray(m.vert_properties)[:, :3].astype(np.float32)
        f = np.asarray(m.tri_verts).astype(np.uint32)
        blob = np.array([len(v), len(f)], np.uint32).tobytes() + v.tobytes() + f.tobytes()
        (d / "mallas" / f"{n}.json").write_text(json.dumps(base64.b64encode(blob).decode()))
        stats[n] = dict(gramos=round(grams(n), 1), bytes=(len(blob) + 2) // 3 * 4 + 2)
        print(f"{n:18s} tris={len(f):6d}  {len(blob) / 1e6:.2f} MB")
    (d / "bosque.json").write_text(json.dumps(dict(especies=data, piezas=stats, estrella=flat16(STAR_LOCAL)),
                                              ensure_ascii=False, separators=(",", ":")))


def rangos(filas):
    """[1,2,3,4,3,2] -> '1 a 4, 3, 2'"""
    if not filas:
        return "–"
    n = 1
    while n < len(filas) and filas[n] == filas[n - 1] + 1:
        n += 1
    cab = f"{filas[0]} a {filas[n - 1]}" if n > 2 else ", ".join(map(str, filas[:n]))
    return ", ".join([cab] + [str(t) for t in filas[n:]])


def cmd_armado():
    L = ["# Tablas de armado", "",
         "Generado con `python bosque.py armado`. El [visor](https://javiglesias2.github.io/arbol-navidad/) muestra lo mismo, ya filtrado para la altura que elijas.", "",
         "**Cómo se leen.** Cada fila es un tramo de tronco con ramas y cada columna, uno de sus zócalos. La receta va desde el tronco hacia afuera, "
         "y entre corchetes está lo que se encastra en las salidas laterales. Las filas se cuentan **desde arriba** (1 = el tramo que lleva la copa), "
         "así que la misma tabla sirve para cualquier altura: la segunda tabla de cada especie dice qué filas usa cada tamaño.", ""]
    for key, sp in ESPECIES.items():
        cf = configs(sp)
        nz = len(sp["tronco"][sp["verde"]]["frames"])
        L += [f"## {sp['nombre']} (*{sp['cientifico']}*)", "",
              ", ".join(f"`{v[1]}` = {n}" for n, v in sp["piezas"].items() if v[1]) + ".", ""]
        if sp.get("nota"):
            L += [f"**Ojo:** {sp['nota']}", ""]
        L += ["| Fila | " + " | ".join(f"Zócalo {i + 1}" for i in range(nz)) + " |", "|---" * (nz + 1) + "|"]
        for t in range(1, max(max(c["filas"], default=0) for c in cf) + 1):
            L.append(f"| {t} | " + " | ".join(f"`{node_str(sp, nd)}`" for nd in sp["ramas"](t)) + " |")
        cols = [n for n in sp["piezas"] if n not in ("base", sp["copa"], "estrella")]
        L += ["", "| Altura | Ancho | Filas, de arriba hacia abajo | " + " | ".join(cols) + " | Total | Filamento |", "|---" * (len(cols) + 5) + "|"]
        for c in cf:
            L.append(f"| {c['alto'] / 10:.0f} cm | {c['ancho'] / 10:.0f} cm | {rangos(c['filas'])} | " +
                     " | ".join(str(c["piezas"].get(n, 0)) for n in cols) +
                     f" | {sum(c['piezas'].values())} | {c['gramos'] / 1000:.2f} kg |".replace(".", ","))
        L += ["", f"El total ya incluye 1 base, 1 {sp['copa']} y 1 estrella.", ""]
    (OUT / "ARMADO.md").write_text("\n".join(L))


if __name__ == "__main__":
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if cmd == "stl":
        cmd_stl(args)
    elif cmd == "check":
        sel = [a for a in args if a in ESPECIES] or list(ESPECIES)
        cm = [float(a) for a in args if a not in ESPECIES] or [60.0]
        sys.exit(1 if cmd_check(sel, cm) else 0)
    elif cmd == "overhang":
        cmd_overhang(args)
    elif cmd == "visor":
        cmd_visor()
    elif cmd == "armado":
        cmd_armado()
    else:
        print(__doc__)
