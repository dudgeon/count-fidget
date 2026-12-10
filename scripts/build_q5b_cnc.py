#!/usr/bin/env python3
"""Q5B option C, CNC version: the printed surround redesigned as one machined 6061 aluminium ring.

Owner's ask (10 Dec 2026): a CNC-machinable case that keeps the two 3/16 in acrylic plates and the printed upper piece,
with design-for-manufacture work on the outer ring to cut cost. Everything except the surround is reused unchanged:
top acrylic, back acrylic, upper piece, the 4 x M2.5 x 25 through screws and nuts, the M2 screws and the feet.

DFM choices (see mechanical/q5b/cnc/README.md for the reasoning). Owner's rules (10 Dec 2026): one setup, no flipping;
smallest tool 1/8 in (3.175 mm).
  * One setup, every feature cut from the top along Z: 2.5D, no undercuts, no side machining, no threads.
    The back face is the stock face (it sits on the back acrylic, unseen).
  * The top acrylic now sits ON the ring (full 47 x 63.25 outline, like the back panel) instead of inside a printed bezel.
    That removes the bezel pocket and its 1.2 mm lip, drops the ring to 14.32 mm (5/8 in plate), and lets the USB-C
    opening be a slot cut down from the ring's top face, roofed by the acrylic. The existing top acrylic is replaced by
    a new full-size cut (top-acrylic-cnc-Q5B.dxf/.svg); the back acrylic, upper piece and all fasteners are unchanged.
  * Every inside vertical corner is R2.2 (a 4 mm or 5/32 in end mill) except two R1.7 corners at the key-end post step,
    which still clear a 1/8 in tool. Deepest cut 14.3 mm (through), about 3.6 x the 4 mm tool diameter.
  * The cavity is 0.4 mm larger per side than the printed ring (walls 1.6 mm), so the R2.2 corners clear the board's
    sharp corners and the upper piece, and the USB-C receptacle needs no groove in the wall.
  * The printed USB shelf and plug backstop are dropped: the GCT USB4105 is held by four soldered shell stakes.
  * Holes are drilled only: 4 x 2.9 mm clearance for the M2.5 screws, 2 x 1.6 mm (M2 tap drill) for the M2 screws,
    which the owner taps by hand (or drives the existing M2 self-tappers into).

Neighbouring parts come from the checked option C assembly STEP (mechanical/q5b/sandwich/enclosure-Q5B-sandwich.step),
mirrored back into the generator frame, so this script does not need KiCad. Bottom-side components the STEP does not
carry are checked as courtyard prisms read from the locked board file.
"""
import json
import math
import sys
from pathlib import Path

import cadquery as cq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from kicad_sexpr import parse, children       # noqa: E402

SRC_STEP = ROOT / 'mechanical/q5b/sandwich/enclosure-Q5B-sandwich.step'
BOARD = ROOT / 'electronics/q5/click-counter-Q5.kicad_pcb'
OUT = ROOT / 'mechanical/q5b/cnc'

# Outline and stack, from the option C design (generator frame: x across, y along, display end at -y, z up).
W, D, Y_TOP, Y_BOT = 47.0, 63.25, -29.5, 33.75
YC = (Y_TOP + Y_BOT) / 2
R_OUT = 3.4
WALL = 1.6                                   # was 2.0 in the printed ring
R_BIG, R_MIN = 2.2, 1.7                      # inside corner radii: 4 mm (5/32 in) end mill; 1/8 in end mill + 0.1 mm
MX, UP_Y, PEG_Y, LOW_Y = 18.5, -24.5, 25.0, 29.55
HOLE_D, M2_TAP_D = 2.9, 1.6
LAND_X, LAND_UP_Y, LAND_LOW_Y, POST_Y = 16.3, -22.2, 22.8, 27.5
USB_Y, USB_AXIS, USB_W, USB_H = -0.4, 5.565, 13.4, 7.2


def load_neighbours():
    a = cq.Assembly.importStep(str(SRC_STEP))
    out = {}
    for name, c in a.objects.items():
        if c.obj is None:
            continue
        s = c.obj.val() if hasattr(c.obj, 'val') else c.obj
        out[name] = s.moved(c.loc).mirror('XZ')      # the STEP is mirrored for export; undo it
    return out


def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1))
    return cq.Workplane('XY').box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def rrect(w, d, r, z0, z1, x=0.0, y=YC):
    return (cq.Workplane('XY').rect(w, d).extrude(z1 - z0).edges('|Z').fillet(r).translate((x, y, z0)))


def fillet_at(wp, r, pts):
    """Fillet the vertical edges of a removal body nearest each (x, y)."""
    for x, y in pts:
        zc = (wp.val().BoundingBox().zmin + wp.val().BoundingBox().zmax) / 2
        wp = wp.edges('|Z').edges(cq.selectors.NearestToPointSelector((x, y, zc))).fillet(r)
    return wp


def build(n):
    FLOOR = n['panel'].BoundingBox().zmax
    PCB_Z, PCB_TOP = n['pcb'].BoundingBox().zmin, n['pcb'].BoundingBox().zmax
    WIN_Z = n['window'].BoundingBox().zmin
    TOP = WIN_Z                                                   # the top acrylic sits on the ring
    POST_TOP = PCB_TOP - 0.15
    xi, y0i, y1i = W / 2 - WALL, Y_TOP + WALL, Y_BOT - WALL       # cavity: x +-21.9, y -27.9 .. 32.15
    ring = cq.Workplane('XY').rect(W, D).extrude(TOP - FLOOR).edges('|Z').fillet(R_OUT).translate((0, YC, FLOOR))
    ops = {}
    ops['cavity'] = rrect(2 * xi, y1i - y0i, R_BIG, POST_TOP, TOP + 1)
    step = rrect(2 * xi, y1i - y0i, R_BIG, PCB_Z, POST_TOP + 0.01)
    for sx in (-1, 1):
        step = step.cut(box(sx * LAND_X, sx * (xi + 1), POST_Y, y1i + 1, PCB_Z - 1, POST_TOP + 1))
    step = fillet_at(step, R_MIN, [(sx * xi, POST_Y) for sx in (-1, 1)])
    ops['post_step'] = fillet_at(step, R_BIG, [(sx * LAND_X, y1i) for sx in (-1, 1)])
    thru = box(-xi, xi, y0i, y1i, FLOOR - 1, PCB_Z + 0.01)
    for sx in (-1, 1):
        thru = thru.cut(box(sx * LAND_X, sx * (xi + 1), y0i - 1, LAND_UP_Y, FLOOR - 2, PCB_Z + 1))
        thru = thru.cut(box(sx * LAND_X, sx * (xi + 1), LAND_LOW_Y, y1i + 1, FLOOR - 2, PCB_Z + 1))
    pts = []
    for sx in (-1, 1):
        pts += [(sx * LAND_X, y0i), (sx * xi, LAND_UP_Y), (sx * LAND_X, y1i), (sx * xi, LAND_LOW_Y)]
    ops['through_opening'] = fillet_at(thru, R_BIG, pts)
    ops['usb_slot'] = box(xi - 0.5, W / 2 + 1, USB_Y - USB_W / 2, USB_Y + USB_W / 2, USB_AXIS - USB_H / 2, TOP + 1)
    holes = None
    for sx in (-1, 1):
        for y, d in ((UP_Y, HOLE_D), (LOW_Y, HOLE_D), (PEG_Y, M2_TAP_D)):
            h = cq.Workplane('XY').circle(d / 2).extrude(TOP - FLOOR + 2).translate((sx * MX, y, FLOOR - 1))
            holes = h if holes is None else holes.union(h)
    ops['holes'] = holes
    for k in ops:
        ring = ring.cut(ops[k])
    z = dict(FLOOR=FLOOR, PCB_Z=PCB_Z, PCB_TOP=PCB_TOP, WIN_Z=WIN_Z, TOP=TOP, POST_TOP=POST_TOP,
             USB_SILL=USB_AXIS - USB_H / 2)
    return ring, ops, z


def make_top_acrylic(window):
    """Full-outline top: the back panel's outline with the existing faceplate's key opening and four holes."""
    t0, t1 = window.BoundingBox().zmin, window.BoundingBox().zmax
    top = cq.Workplane('XY').rect(W, D).extrude(t1 - t0).edges('|Z').fillet(R_OUT).translate((0, YC, t0))
    face = cq.Workplane().add(window).faces('<Z').val()
    for w in face.innerWires():
        top = top.cut(cq.Workplane().add(cq.Solid.extrudeLinear(cq.Face.makeFromWires(w), cq.Vector(0, 0, t1 - t0 + 2))
                                         .translate(cq.Vector(0, 0, -1))))
    return top


def courtyards(PCB_Z):
    """Bottom-side footprints of the locked board as conservative prisms from the back acrylic up to the board."""
    root = parse(BOARD.read_text())
    out = []
    for fp in children(root, 'footprint'):
        if children(fp, 'layer')[0][1] != 'B.Cu':
            continue
        at = children(fp, 'at')[0]
        x, y, rot = float(at[1]), float(at[2]), (float(at[3]) if len(at) > 3 else 0.0)
        ref = [p[2] for p in children(fp, 'property') if p[1] == 'Reference'][0]
        pts = []
        for kind in ('fp_line', 'fp_rect', 'fp_poly', 'fp_circle'):
            for g in children(fp, kind):
                ly = children(g, 'layer')
                if not ly or ly[0][1] != 'B.CrtYd':
                    continue
                for key in ('start', 'end', 'center'):
                    pts += [(float(s[1]), float(s[2])) for s in children(g, key)]
                for pl in children(g, 'pts'):
                    pts += [(float(s[1]), float(s[2])) for s in children(pl, 'xy')]
        if not pts:
            continue
        r = math.radians(-rot)
        P = [(x + px * math.cos(r) - py * math.sin(r) - 21, y + px * math.sin(r) + py * math.cos(r) - 27) for px, py in pts]
        xs, ys = [p[0] for p in P], [p[1] for p in P]
        if max(xs) - min(xs) < 0.2 or max(ys) - min(ys) < 0.2 or ref == 'J1':   # test pads (circle courtyards); J1 is checked as its STEP body
            continue
        out.append((ref, box(min(xs), max(xs), min(ys), max(ys), PCB_Z - 6.0, PCB_Z)))
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    n = load_neighbours()
    ring, ops, z = build(n)
    R = ring.val()
    top = make_top_acrylic(n['window'])
    n['top_acrylic'] = top.val()
    old_window = n.pop('window')
    T = n['top_acrylic']
    hits = []
    # ring against everything except the M2 screws (they thread into the 1.6 mm holes by design)
    for k in [k for k in n if k not in ('surround', 'top_acrylic') and not k.startswith('m2-')]:
        v = R.intersect(n[k]).Volume()
        if v > 1e-4:
            hits.append(dict(a='ring', b=k, mm3=round(v, 5)))
    # new top acrylic against everything except the screws that pass through its holes
    for k in [k for k in n if k not in ('surround', 'top_acrylic')]:
        v = T.intersect(n[k]).Volume()
        if v > 1e-4:
            hits.append(dict(a='top_acrylic', b=k, mm3=round(v, 5)))
    v = T.intersect(R).Volume()
    if v > 1e-4:
        hits.append(dict(a='top_acrylic', b='ring', mm3=round(v, 5)))
    cy = courtyards(z['PCB_Z'])
    for ref, s in cy:
        v = R.intersect(s.val()).Volume()
        if v > 1e-4:
            hits.append(dict(a='ring', b=f'courtyard-{ref}', mm3=round(v, 5)))
    # keycaps at rest and pressed (4 mm travel) against the new top acrylic: the opening is unchanged
    for k in [k for k in n if k.startswith('keycap')]:
        for dz in (0.0, -4.0):
            v = T.intersect(n[k].translate(cq.Vector(0, 0, dz))).Volume()
            if v > 1e-4:
                hits.append(dict(a='top_acrylic', b=f'{k}@{dz}', mm3=round(v, 5)))
    # straight vertical drop-in paths (0..30 mm, 0.5 mm steps) for everything that goes in from the top
    motion, tests = [], 0
    board = ['pcb', 'holder', 'oled_max', 'usb'] + [k for k in n if k.startswith('switch-')]
    stages = [('board', [n[k] for k in board] + [s.val() for _, s in cy]), ('upper', [n['upper']]),
              ('keycaps', [n[k] for k in n if k.startswith('keycap')])]
    for stage, parts in stages:
        for step in range(1, 61):
            for p in parts:
                tests += 1
                v = R.intersect(p.translate(cq.Vector(0, 0, step * 0.5))).Volume()
                if v > 1e-4:
                    motion.append(dict(stage=stage, dz=step * 0.5, mm3=round(v, 5)))
    # USB-C plug envelope: the printed ring's 13.4 x 7.2 opening, pushed out from the receptacle mouth
    plug = (cq.Workplane('YZ').rect(USB_W - 0.02, USB_H - 0.02).extrude(12).edges('|X').fillet(1.0)
            .translate((n['usb'].BoundingBox().xmax, USB_Y, USB_AXIS))).val()
    plug_hit = R.intersect(plug).Volume() + T.intersect(plug).Volume()
    pcb, up, usb = n['pcb'].BoundingBox(), n['upper'].BoundingBox(), n['usb'].BoundingBox()
    xi = W / 2 - WALL
    dist = {
        'board_edge_to_cavity_wall': xi - pcb.xmax,
        'board_edge_to_key_end_post': POST_Y - pcb.ymax,
        'board_corner_inside_R1.7_post_corner': R_MIN - math.hypot(pcb.xmax - (xi - R_MIN), pcb.ymax - (POST_Y - R_MIN)),
        'board_corner_inside_R2.2_cavity_corner': R_BIG - math.hypot(pcb.xmax - (xi - R_BIG), (Y_TOP + WALL + R_BIG) - pcb.ymin),
        'usb_mouth_to_cavity_wall': xi - usb.xmax,
        'upper_piece_to_post_top': up.zmin - z['POST_TOP'],
        'upper_piece_top_to_ring_top': z['TOP'] - up.zmax,
        'wall_min': WALL,
        'usb_sill_under_slot': z['USB_SILL'] - z['FLOOR'],
        'post_hole_web_to_post_face': (LOW_Y - HOLE_D / 2) - POST_Y,
        'smallest_inside_corner_radius': R_MIN,
        'm2_thread_in_land': z['PCB_Z'] - n['m2-1'].BoundingBox().zmin,
    }
    bb = R.BoundingBox()
    solid_ok = R.isValid() and len(ring.solids().vals()) == 1 and T.isValid()
    report = dict(
        part='Q5B CNC ring (replaces surround-Q5B.stl) + full-size top acrylic', status='CAD fit candidate; not machined or fitted yet',
        material='6061-T6 aluminium (6082-T6 equivalent)', envelope_mm=[round(bb.xlen, 3), round(bb.ylen, 3), round(bb.zlen, 3)],
        volume_mm3=round(R.Volume(), 1), mass_g_6061=round(R.Volume() * 2.70e-3, 1), valid_solids=solid_ok,
        setups=['one setup, all features from the top along Z; back face = stock face'],
        tools=['4 mm or 5/32 in flat end mill (R2.2 corners, 14.3 mm deepest, through)',
               '1/8 in flat end mill (two R1.7 corners at the key-end post step, 8.3 mm deep)',
               '2.9 mm (or #33) and 1.6 mm (1/16 in) drills'],
        z_levels_above_back_acrylic_top={k: round(v - z['FLOOR'], 3) for k, v in z.items()},
        intersections=hits, plug_envelope_intersection_mm3=round(plug_hit, 5),
        assembly_path_checks=dict(tests=tests, collisions=motion, step_mm=0.5, max_lift_mm=30),
        bottom_courtyards_checked=len(cy),
        clearances_mm={k: round(v, 3) for k, v in dist.items()},
        limitations=['Neighbouring parts are the option C CAD envelopes; nothing here has been machined or fitted.',
                     'Bottom-side components are checked as courtyard prisms, not vendor 3D bodies (conservative).',
                     'No support under the USB-C receptacle (the printed shelf is dropped): relies on its four soldered shell stakes.'],
        source_step_sha256=__import__('hashlib').sha256(SRC_STEP.read_bytes()).hexdigest(),
        generator_sha256=__import__('hashlib').sha256(Path(__file__).read_bytes()).hexdigest(),
        cadquery_version=cq.__version__)
    print(json.dumps(dict(hits=hits, motion=motion[:5], plug=plug_hit, dist=report['clearances_mm'], valid=solid_ok,
                          mass=report['mass_g_6061'], env=report['envelope_mm']), indent=1))
    assert solid_ok and not hits and not motion and plug_hit < 1e-4
    export(ring, top, n, z, report)


def write_top_svg(path, top, z):
    """Top acrylic drawn as seen from above (cut it top face up). Red = cut through."""
    m = 2.0
    face = top.faces('>Z').val()
    paths = []
    for wire in [face.outerWire()] + face.innerWires():
        pts = []
        for e in wire.Edges():
            pts += [e.positionAt(t / 16) for t in range(17)]
        paths.append('M' + ' L'.join(f'{p.x + W / 2 + m:.3f},{(p.y - Y_TOP) + m:.3f}' for p in pts) + ' Z')
    w, h = W + 2 * m, D + 2 * m
    body = '\n'.join(f'  <path d="{d}" fill="none" stroke="#ff0000" stroke-width="0.1"/>' for d in paths)
    path.write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}mm" height="{h:.3f}mm" '
                    f'viewBox="0 0 {w:.3f} {h:.3f}">\n  <!-- Count Fidget Q5B CNC version, TOP acrylic: clear cast acrylic 3/16 in (4.76 mm), 1 part, '
                    f'seen from above. Red = cut through: outline {W} x {D} mm R{R_OUT}, key opening 38.1 x 19.2 mm, 4 x 2.9 mm holes. '
                    f'Same outline as the back panel. Display end at the top of the drawing. Lines are 0.1 mm wide so they show on screen: '
                    f'set them to hairline if your laser needs it. -->\n{body}\n</svg>\n')


def export(ring, top, n, z, report):
    mirror = lambda s: s.mirror('XZ')     # same handedness as every other Q5B export
    part = mirror(ring.translate((0, -YC, -z['FLOOR'])))     # part frame: centred in plan, z = 0 on the back face
    cq.exporters.export(part, str(OUT / 'ring-cnc-Q5B.step'))
    cq.exporters.export(part, str(OUT / 'ring-cnc-Q5B.stl'), tolerance=0.01, angularTolerance=0.1)
    tface = mirror(top).faces('<Z').val().translate(cq.Vector(0, 0, -z['WIN_Z']))
    cq.exporters.export(cq.Workplane('XY').add(tface), str(OUT / 'top-acrylic-cnc-Q5B.dxf'))
    write_top_svg(OUT / 'top-acrylic-cnc-Q5B.svg', top, z)
    assy = cq.Assembly(name='Count-Fidget-Q5B-CNC')
    assy.add(mirror(ring), name='ring-6061', color=cq.Color('#b9bdc2'))
    colours = {'upper': '#e59a3a', 'top_acrylic': '#d8f0f4', 'panel': '#d8f0f4', 'pcb': '#1f6b3a', 'holder': '#ece6d6',
               'oled_max': '#1d3f73', 'usb': '#b7bcc0'}
    for k, s in n.items():
        if k == 'surround':
            continue
        col = colours.get(k, '#f4f3ef' if k.startswith('keycap') else '#202326' if 'base' in k else '#dfe8ea' if 'top' in k
                          else '#222222' if k.startswith('feet') else '#9aa3aa')
        assy.add(cq.Workplane().add(s.mirror('XZ')), name=k, color=cq.Color(col))
    assy.export(str(OUT / 'enclosure-Q5B-cnc.step'))
    (OUT / 'fit-report.json').write_text(json.dumps(report, indent=2) + '\n')
    mesh = Path('/tmp/q5b-cnc-meshes')                     # render inputs only, not committed
    if mesh.exists():
        for f in mesh.glob('*.stl'):
            f.unlink()
    mesh.mkdir(parents=True, exist_ok=True)
    cq.exporters.export(mirror(ring), str(mesh / 'ring.stl'), tolerance=0.01, angularTolerance=0.05)
    for k, s in n.items():
        if k != 'surround':
            cq.exporters.export(cq.Workplane().add(s.mirror('XZ')), str(mesh / f'{k}.stl'), tolerance=0.02, angularTolerance=0.1)
    (mesh / 'z.json').write_text(json.dumps(z))


if __name__ == '__main__':
    main()
