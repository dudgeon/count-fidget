#!/usr/bin/env python3
"""Stills of the Q5B CNC ring and its assembly (Blender bpy, Cycles CPU).

Inputs are the per-part STLs that scripts/build_q5b_cnc.py writes to /tmp/q5b-cnc-meshes (millimetres, Q5B export
frame). Appearance only: the board, display, holder and switch bodies are the fit envelopes, not photoreal models.
Usage: python render.py OUT_DIR [--samples 96] [--only name]
"""
import argparse
import math
from pathlib import Path

import bpy
from mathutils import Vector

MESH = Path('/tmp/q5b-cnc-meshes')

MATS = {
    'alu': dict(color=(0.72, 0.73, 0.75, 1), metallic=1.0, rough=0.32),
    'acrylic': dict(color=(0.93, 0.98, 1.0, 1), transmission=1.0, rough=0.02, ior=1.49),
    'petg': dict(color=(0.90, 0.45, 0.10, 1), rough=0.45),
    'pcb': dict(color=(0.05, 0.28, 0.12, 1), rough=0.35),
    'cream': dict(color=(0.85, 0.82, 0.74, 1), rough=0.5),
    'oled': dict(color=(0.02, 0.03, 0.06, 1), rough=0.15),
    'steel': dict(color=(0.70, 0.71, 0.73, 1), metallic=1.0, rough=0.25),
    'black': dict(color=(0.03, 0.03, 0.035, 1), rough=0.5),
    'clear_pc': dict(color=(0.9, 0.95, 0.95, 1), transmission=0.9, rough=0.1, ior=1.58),
    'keycap': dict(color=(0.93, 0.92, 0.89, 1), rough=0.55),
}


def part_mat(name):
    if name == 'ring': return 'alu'
    if name in ('top_acrylic', 'panel'): return 'acrylic'
    if name == 'upper': return 'petg'
    if name == 'pcb': return 'pcb'
    if name == 'holder': return 'cream'
    if name == 'oled_max': return 'oled'
    if name.startswith(('screws', 'nuts', 'm2', 'usb')): return 'steel'
    if name.startswith('keycap'): return 'keycap'
    if name.endswith('-top'): return 'clear_pc'
    return 'black'


def material(key):
    m = bpy.data.materials.get(key)
    if m:
        return m
    spec = MATS[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = spec['color']
    p.inputs['Metallic'].default_value = spec.get('metallic', 0.0)
    p.inputs['Roughness'].default_value = spec.get('rough', 0.5)
    if 'transmission' in spec:
        p.inputs['Transmission Weight'].default_value = spec['transmission']
        p.inputs['IOR'].default_value = spec['ior']
    return m


def scene(samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    s.cycles.device = 'CPU'
    s.cycles.samples = samples
    s.cycles.use_denoising = True
    s.render.resolution_x, s.render.resolution_y = 1600, 1100
    s.view_settings.view_transform = 'AgX'
    world = bpy.data.worlds.new('w'); s.world = world; world.use_nodes = True
    env = world.node_tree.nodes.new('ShaderNodeTexEnvironment')
    env.image = bpy.data.images.load(str(Path(bpy.utils.system_resource('DATAFILES')) / 'studiolights/world/studio.exr'))
    bg = world.node_tree.nodes['Background']; bg.inputs['Strength'].default_value = 0.7
    world.node_tree.links.new(env.outputs['Color'], bg.inputs['Color'])
    bpy.ops.mesh.primitive_plane_add(size=2000, location=(0, 0, -6))
    floor = bpy.context.object
    fm = bpy.data.materials.new('floor'); fm.use_nodes = True
    fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.30, 0.31, 0.33, 1)
    fm.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.8
    floor.data.materials.append(fm)
    for loc, energy, size in (((60, -80, 120), 2.5e4, 50), ((-90, 40, 80), 1.0e4, 70)):
        bpy.ops.object.light_add(type='AREA', location=loc)
        L = bpy.context.object; L.data.energy = energy; L.data.size = size
        L.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return s, floor


def load(names, offsets=None):
    objs = {}
    for n in names:
        bpy.ops.wm.stl_import(filepath=str(MESH / f'{n}.stl'))
        o = bpy.context.object
        o.name = n
        o.data.materials.append(material(part_mat(n)))
        for f in o.data.polygons:
            f.use_smooth = False
        if offsets and n in offsets:
            o.location.z += offsets[n]
        objs[n] = o
    return objs


def camera(s, loc, target, lens=70):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object
    c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = lens
    s.camera = c
    return c


ALL = None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--samples', type=int, default=96)
    ap.add_argument('--only')
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    parts = sorted(p.stem for p in MESH.glob('*.stl'))
    shots = {
        # name: (parts, z offsets, camera loc, target, lens)
        '1-hero': (parts, {}, (110, -140, 120), (0, 2, 8), 60),
        '2-ring-top': (['ring'], {}, (95, -120, 150), (0, 2, 7), 60),
        '3-ring-bottom': (['ring'], {}, (95, -120, 150), (0, -2, 7), 60),
        '4-exploded': (parts, {'top_acrylic': 34, 'screws-1': 52, 'screws-2': 52, 'screws-3': 52, 'screws-4': 52, 'keycap-1': 44,
                               'keycap-2': 44, 'switch-1-top': 22, 'switch-1-base': 22, 'switch-2-top': 22, 'switch-2-base': 22,
                               'upper': 20, 'm2-1': 26, 'm2-2': 26, 'pcb': 12, 'holder': 12, 'oled_max': 12, 'usb': 12,
                               'panel': -14, 'nuts-1': -22, 'nuts-2': -22, 'nuts-3': -22, 'nuts-4': -22,
                               'feet-1': -28, 'feet-2': -28, 'feet-3': -28, 'feet-4': -28},
                       (200, -250, 170), (0, 0, 16), 55),
        '5-usb-side': (parts, {}, (165, -55, 70), (0, 2, 6), 70),
    }
    for name, (names, off, loc, tgt, lens) in shots.items():
        if a.only and a.only != name:
            continue
        s, floor = scene(a.samples)
        objs = load(names, off)
        if name == '3-ring-bottom':                    # shown flipped, back face up
            o = objs['ring']; o.rotation_euler.x = math.pi; o.location.z = 20.0
            bpy.context.view_layer.update()
        lo = min(min((o.matrix_world @ Vector(v)).z for v in o.bound_box) for o in objs.values())
        floor.location.z = lo - 0.01
        camera(s, loc, tgt, lens)
        s.render.filepath = str(out / f'{name}.png')
        bpy.ops.render.render(write_still=True)
        print('wrote', name, flush=True)


if __name__ == '__main__':
    main()
