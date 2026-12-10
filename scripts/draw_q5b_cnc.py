#!/usr/bin/env python3
"""A3 2:1 drawing of the Q5B CNC ring for a machine shop (PDF + PNG), in the STEP's part frame.

The STEP (mechanical/q5b/cnc/ring-cnc-Q5B.step) is the master geometry; this sheet carries the material, finish,
tolerances, setups and the dimensions that matter for fit. Views are true sections of the generated solid.
"""
import sys
from pathlib import Path

import cadquery as cq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_q5b_cnc as c      # noqa: E402

OUT = ROOT / 'mechanical/q5b/cnc'
S = 2.0                         # drawing scale
INK, THIN, HID = '#111111', 0.35, '#555555'


def part_and_levels():
    n = c.load_neighbours()
    ring, _, z = c.build(n)
    part = ring.translate((0, -c.YC, -z['FLOOR'])).mirror('XZ').val()
    lv = {k: v - z['FLOOR'] for k, v in z.items()}
    return part, lv


def gy(y):
    """Generator-frame y to part-frame y (the export is centred and mirrored)."""
    return -(y - c.YC)


def edges_xy(shape, z):
    sec = shape.intersect(cq.Solid.makeBox(200, 200, 1e-3, cq.Vector(-100, -100, z)))
    out = []
    for e in sec.Edges():
        if abs(e.startPoint().z - e.endPoint().z) > 1e-6 or abs(e.startPoint().z - z) > 0.01:
            continue
        pts = [e.positionAt(t) for t in [i / 24 for i in range(25)]]
        out.append([(p.x, p.y) for p in pts])
    return out


def section_faces(shape, axis, at):
    """Triangulated cut face of the solid on the plane axis = at, returned as 2D (u, z) triangles."""
    if axis == 'x':
        slab = cq.Solid.makeBox(1e-3, 200, 100, cq.Vector(at, -100, -10))
    else:
        slab = cq.Solid.makeBox(200, 1e-3, 100, cq.Vector(-100, at, -10))
    sec = shape.intersect(slab)
    tris = []
    for f in sec.Faces():
        n = f.normalAt()
        if (axis == 'x' and abs(n.x) < 0.99) or (axis == 'y' and abs(n.y) < 0.99):
            continue
        vs, ts = f.tessellate(0.01, 0.1)
        for t in ts:
            tris.append([((v.y if axis == 'x' else v.x), v.z) for v in (vs[i] for i in t)])
    return tris


class Sheet:
    def __init__(self):
        self.fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, 420); self.ax.set_ylim(0, 297); self.ax.set_aspect('equal'); self.ax.axis('off')
        self.ax.add_patch(plt.Rectangle((10, 10), 400, 277, fill=False, lw=0.8, color=INK))

    def poly(self, pts, ox, oy, flip=False, **kw):
        xs = [ox + S * (-p[0] if flip else p[0]) for p in pts]
        ys = [oy + S * p[1] for p in pts]
        self.ax.plot(xs, ys, **kw)

    def text(self, x, y, s, size=7, **kw):
        kw.setdefault('color', INK)
        self.ax.text(x, y, s, fontsize=size, family='DejaVu Sans', **kw)

    def dim(self, p0, p1, off, label, size=6.5, vertical=False):
        """Linear dimension between sheet points p0 and p1, offset perpendicular by off (sheet mm)."""
        (x0, y0), (x1, y1) = p0, p1
        if vertical:
            xa = x0 + off
            self.ax.plot([x0, xa + (1.5 if off > 0 else -1.5)], [y0, y0], lw=0.3, color=INK)
            self.ax.plot([x1, xa + (1.5 if off > 0 else -1.5)], [y1, y1], lw=0.3, color=INK)
            self.ax.annotate('', (xa, y1), (xa, y0), arrowprops=dict(arrowstyle='<|-|>', lw=0.4, color=INK, shrinkA=0, shrinkB=0, mutation_scale=5))
            self.text(xa + (1.2 if off > 0 else -1.2), (y0 + y1) / 2, label, size, rotation=90, ha='center' if False else ('left' if off > 0 else 'right'), va='center')
        else:
            ya = y0 + off
            self.ax.plot([x0, x0], [y0, ya + (1.5 if off > 0 else -1.5)], lw=0.3, color=INK)
            self.ax.plot([x1, x1], [y1, ya + (1.5 if off > 0 else -1.5)], lw=0.3, color=INK)
            self.ax.annotate('', (x1, ya), (x0, ya), arrowprops=dict(arrowstyle='<|-|>', lw=0.4, color=INK, shrinkA=0, shrinkB=0, mutation_scale=5))
            self.text((x0 + x1) / 2, ya + (0.8 if off > 0 else -0.8), label, size, ha='center', va='bottom' if off > 0 else 'top')

    def leader(self, p, q, label, size=6.5):
        self.ax.annotate(label, p, q, fontsize=size, color=INK, arrowprops=dict(arrowstyle='-|>', lw=0.4, color=INK, mutation_scale=5),
                         ha='left' if q[0] >= p[0] else 'right', va='center')


def main():
    part, lv = part_and_levels()
    sh = Sheet()
    ax = sh.ax
    W, D = c.W, c.D
    hx, hy_up, hy_low, hy_m2 = c.MX, gy(c.UP_Y), gy(c.LOW_Y), gy(c.PEG_Y)
    H = lv['TOP']
    # ---------------- plan view from the top (the only setup) --------------------------------------------------------
    ox, oy = 105, 168
    top = oy + S * D / 2; bot = oy - S * D / 2; lft = ox - S * W / 2; rgt = ox + S * W / 2
    sh.text(ox, top + 22, 'VIEW FROM TOP (the one setup)  2:1', 8.5, ha='center', weight='bold')
    sh.text(ox, top + 17, 'display end', 6.5, ha='center', color=HID)
    sh.text(ox, bot - 30, 'key end', 6.5, ha='center', color=HID)
    for z, kw in ((H - 0.05, dict(lw=0.9, color=INK)), (lv['POST_TOP'] - 0.2, dict(lw=0.45, color=INK)),
                  (lv['PCB_Z'] - 0.5, dict(lw=0.45, color=INK)), (lv['USB_SILL'] - 0.2, dict(lw=0.35, color=INK))):
        for e in edges_xy(part, z):
            sh.poly(e, ox, oy, **kw)
    sh.dim((lft, top), (rgt, top), 9, f'{W:.2f}')
    sh.dim((rgt, bot), (rgt, top), 24, f'{D:.2f}', vertical=True)
    cw, cd = W - 2 * c.WALL, D - 2 * c.WALL
    sh.dim((ox - S * cw / 2, top - S * c.WALL), (ox + S * cw / 2, top - S * c.WALL), 4, f'{cw:.2f} cavity', 6)
    sh.dim((lft + S * c.WALL, oy - S * cd / 2), (lft + S * c.WALL, oy + S * cd / 2), -14, f'{cd:.2f} cavity', 6, vertical=True)
    sh.dim((ox - S * hx, bot), (ox + S * hx, bot), -9, f'{2 * hx:.2f} hole pattern (both rows)', 6)
    sh.dim((ox - S * c.LAND_X, bot), (ox + S * c.LAND_X, bot), -18, f'{2 * c.LAND_X:.2f} between lands', 6)
    sh.dim((lft, oy + S * hy_up), (lft, oy + S * hy_low), -24, f'{hy_up - hy_low:.2f}  Ø2.9 rows', 6, vertical=True)
    sh.dim((rgt, oy), (rgt, oy + S * hy_up), 4, f'{hy_up:.3f}', 6, vertical=True)
    sh.dim((rgt, oy + S * hy_low), (rgt, oy + S * hy_m2), 4, f'{hy_m2 - hy_low:.2f}', 6, vertical=True)
    sh.dim((rgt, oy + S * hy_low), (rgt, oy), 4, f'{-hy_low:.3f}', 6, vertical=True)
    ny0, ny1 = gy(c.USB_Y + c.USB_W / 2), gy(c.USB_Y - c.USB_W / 2)
    sh.dim((rgt, oy + S * ny1), (rgt, oy + S * ny0), 14, f'{c.USB_W:.2f} USB slot', 6, vertical=True)
    sh.leader((ox - S * hx - 1.5, oy + S * hy_up + 1.5), (lft - 6, top + 10), '4x Ø2.90 THRU (drill)')
    sh.leader((ox + S * hx + 1, oy + S * hy_m2), (rgt + 32, bot + 30), '2x Ø1.60 THRU (drill)\nM2 tap drill: customer taps.\nDo not tap.')
    sh.leader((ox + S * (cw / 2 - 0.65), oy + S * (cd / 2 - 0.65)), (rgt + 30, top - 8), 'R2.2 typ. (all inside corners\nexcept the two R1.7)')
    sh.leader((ox - S * (cw / 2 - 0.5), oy + S * (gy(c.POST_Y) - 0.5)), (lft - 6, bot + 22), '2x R1.7 (post step):\nsmallest, 1/8 in tool')
    sh.leader((ox + S * (W / 2 - 0.9), oy + S * (D / 2 - 0.9)), (rgt + 30, top + 6), 'R3.4 outside corners')
    sh.leader((ox - S * (c.LAND_X + 2), oy + S * (hy_up + 2.5)), (ox - 8, top - 22), '4 corner lands (board seat)')
    sh.leader((ox - S * (c.LAND_X + 2), oy + S * (hy_low - 0.5)), (ox - 6, bot + 20), 'key-end posts (one step higher)')
    # ---------------- section A-A (x = hole row) ---------------------------------------------------------------------
    oxa, oya = 205, 205
    AX = 20.6
    sh.text(oxa + S * D / 2, oya + S * H + 12, f'SECTION A-A  (through the lands beside the holes, x = {AX:.1f})  2:1', 8.5, ha='center', weight='bold')
    tris = section_faces(part, 'x', AX)
    ax.add_collection(PolyCollection([[(oxa + S * (D / 2 + u), oya + S * v) for u, v in t] for t in tris], facecolor='#c9ccd0', edgecolor='none', hatch='////', lw=0))
    ax.plot([oxa - 3, oxa + S * D + 3], [oya, oya], lw=0.3, color=HID, ls='--')
    sh.text(oxa - 3, oya - 4, '0 = back face (stock face, not machined)', 6, color=HID)
    sh.text(oxa, oya + S * H + 3, 'key end', 6, color=HID); sh.text(oxa + S * D, oya + S * H + 3, 'display end', 6, color=HID, ha='right')
    for z_, lab, dy in ((H, f"{H:.2f} +0/-0.10 overall (top face)", 0), (lv['POST_TOP'], f"{lv['POST_TOP']:.2f} key-end post top", 2.5),
                        (lv['PCB_Z'], f"{lv['PCB_Z']:.2f} land top (board seat)", -2.5)):
        y_ = oya + S * z_
        ax.plot([oxa + S * D + 2, oxa + S * D + 6], [y_, y_ + dy], lw=0.3, color=INK)
        sh.text(oxa + S * D + 7, y_ + dy, lab, 6.2, va='center')
    # ---------------- section B-B (through the USB slot) -------------------------------------------------------------
    oxb, oyb = 270, 118
    sh.text(oxb, oyb + S * H + 12, 'SECTION B-B  (through the USB-C slot)  2:1', 8.5, ha='center', weight='bold')
    tris = section_faces(part, 'y', gy(c.USB_Y))
    ax.add_collection(PolyCollection([[(oxb + S * u, oyb + S * v) for u, v in t] for t in tris], facecolor='#c9ccd0', edgecolor='none', hatch='////', lw=0))
    sh.dim((oxb + S * W / 2, oyb), (oxb + S * W / 2, oyb + S * lv['USB_SILL']), 5, f"{lv['USB_SILL']:.2f} sill", 6, vertical=True)
    sh.dim((oxb - S * W / 2, oyb), (oxb - S * W / 2, oyb + S * H), -5, f'{H:.2f}', 6, vertical=True)
    sh.text(oxb, oyb - 6, 'slot open to the top face; the top acrylic closes it', 6, ha='center')
    sh.text(oxb, oyb - 10.5, f'walls {c.WALL:.2f}', 6, ha='center')
    # ---------------- notes + title block ---------------------------------------------------------------------------
    notes = [
        'NOTES',
        '1. Master geometry: ring-cnc-Q5B.step (mm). This sheet sets material, finish, tolerances and',
        '    the dimensions shown; everything else per the STEP.',
        '2. Material: 6061-T6 aluminium (6082-T6 acceptable). Stock: 5/8 in (15.9 mm) plate or bar.',
        '3. ONE SETUP: every feature is cut from the top along Z. 2.5D, no undercuts, no side features.',
        '    The back face (z = 0) may be left as stock face; it sits against acrylic and is not seen.',
        '4. Inside corners: R2.2 typical (4 mm / 5/32 in end mill), 2x R1.7 minimum (1/8 in end mill).',
        '    Deepest cut 14.32 (the through opening).',
        '5. General tolerance ISO 2768-m. Overall height 14.32 +0/-0.10.',
        '6. Holes: drill only. No threads, no inserts. The 2x Ø1.60 are tapped M2 x 0.4 by the customer.',
        '7. Finish: bead blast; clear or black Type II anodize optional. Break sharp edges 0.1-0.3.',
        '8. Cosmetic faces: the four outside walls. No clamp marks there.',
    ]
    for i, t in enumerate(notes):
        sh.text(200, 82 - i * 5.0, t, 7 if i else 8.5, weight='bold' if i == 0 else 'normal')
    ax.add_patch(plt.Rectangle((330, 12), 78, 30, fill=False, lw=0.6, color=INK))
    for i, t in enumerate(['Count Fidget Q5B: CNC ring', 'ring-cnc-Q5B  ·  qty 1-4  ·  2:1  ·  mm',
                           '6061-T6  ·  1 setup', 'scripts/draw_q5b_cnc.py', 'github.com/dudgeon/count-fidget']):
        sh.text(333, 37 - i * 5.5, t, 7.5 if i == 0 else 6, weight='bold' if i == 0 else 'normal')
    sh.fig.savefig(OUT / 'ring-cnc-Q5B-drawing.pdf')
    sh.fig.savefig(OUT / 'ring-cnc-Q5B-drawing.png', dpi=150)
    print('levels', {k: round(v, 3) for k, v in lv.items()})


if __name__ == '__main__':
    main()
