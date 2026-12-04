"""Blender scene builder for documentary 3D shots (runs inside bpy).

usage: python3 documentary/engine/scene3d.py <doc.json> <shot_id> <out_dir> <nframes> [--still] [--samples N]

One persistent world per episode ("boston1919": the North End waterfront, Jan 1919) plus interior sets.
Everything is procedural (no downloaded models), so every asset is original and commercially usable,
and every shot reuses the same buildings, props and character specs: consistency by construction.

World axes (meters): X along Commercial Street, +Y toward the harbor, Z up.
"""
import json
import math
import os
import random
import sys

import bpy  # noqa: I001  (the pip bpy wheel must be imported before bmesh)
import bmesh
import numpy as np
from mathutils import Vector

D2R = math.pi / 180
FPS = 15
TANK = Vector((0.0, 24.0, 0.0))
TANK_R, TANK_H = 13.5, 15.2          # ~90 ft diameter, ~50 ft tall
HARBOR_Y = 42.0

# ------------------------------------------------------------------ materials / primitives

_M = {}


def hexrgb(h, a=1.0):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (a,)


def mat(name, color, rough=0.6, metal=0.0, emit=None, es=0.0, alpha=1.0, noise=0.0, bump=0.0):
    key = (name, color, rough, metal, emit, es, alpha, noise, bump)
    if key in _M:
        return _M[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexrgb(color)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = hexrgb(emit)
        b.inputs["Emission Strength"].default_value = es
    if alpha < 1.0:
        b.inputs["Alpha"].default_value = alpha
        try:
            m.surface_render_method = "BLENDED"
        except Exception:
            m.blend_method = "BLEND"
    if noise or bump:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 2.5
        nz.inputs["Detail"].default_value = 6
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        if noise:
            mix = nt.nodes.new("ShaderNodeMixRGB")
            mix.blend_type = "MULTIPLY"
            mix.inputs["Fac"].default_value = noise
            mix.inputs["Color1"].default_value = hexrgb(color)
            nt.links.new(nz.outputs["Fac"], mix.inputs["Color2"])
            nt.links.new(mix.outputs["Color"], b.inputs["Base Color"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump")
            bp.inputs["Strength"].default_value = bump
            nt.links.new(nz.outputs["Fac"], bp.inputs["Height"])
            nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    _M[key] = m
    return m


def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent:
        o.parent = parent
    return o


def mesh_obj(name, bm, material, parent=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if material:
        me.materials.append(material)
    o = bpy.data.objects.new(name, me)
    return link(o, parent)


def box(name, size, loc, material, rot=(0, 0, 0), parent=None, origin="center", bevel=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    sx, sy, sz = size
    for v in bm.verts:
        v.co.x *= sx
        v.co.y *= sy
        v.co.z *= sz
        if origin == "bottom":
            v.co.z += sz / 2
        elif origin == "top":
            v.co.z -= sz / 2
    if bevel:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect="EDGES")
    o = mesh_obj(name, bm, material, parent)
    o.location = loc
    o.rotation_euler = rot
    return o


def cyl(name, r, depth, loc, material, rot=(0, 0, 0), verts=16, parent=None, origin="center", r2=None, cap=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=depth)
    if origin == "bottom":
        bmesh.ops.translate(bm, vec=(0, 0, depth / 2), verts=bm.verts)
    elif origin == "top":
        bmesh.ops.translate(bm, vec=(0, 0, -depth / 2), verts=bm.verts)
    o = mesh_obj(name, bm, material, parent)
    o.location = loc
    o.rotation_euler = rot
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def sphere(name, r, loc, material, parent=None, seg=12, scale=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(6, seg // 2), radius=r)
    o = mesh_obj(name, bm, material, parent)
    o.location = loc
    o.scale = scale
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None)
    link(o, parent)
    o.location = loc
    return o


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ sky / light

SKY = {  # horizon, zenith, world strength, sun elevation, sun strength, sun color
    "noon":      ("#c9d6e2", "#4f80c0", 0.5, 26, 6.5, "#fff1dc"),
    "afternoon": ("#e2d6c0", "#5d83b6", 0.46, 17, 6.0, "#ffe2b8"),
    "day":       ("#c9d6e2", "#4f80c0", 0.38, 30, 6.0, "#fff1dc"),
    "dawn":      ("#f1c7a2", "#5a6f98", 0.3, 7, 4.0, "#ffc08a"),
    "sunset":    ("#f39a4e", "#2f3f6a", 0.3, 5, 4.6, "#ff9448"),
    "dusk":      ("#b9785e", "#232a45", 0.22, -2, 0.0, "#ff9c52"),
    "night":     ("#1b2338", "#05070e", 0.12, -20, 0.0, "#8aa2ff"),
}


def setup_world(time):
    hz, ze, strength, elev, sstr, scol = SKY.get(time, SKY["noon"])
    sc = bpy.context.scene
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes["Background"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = hexrgb(hz)
    ramp.color_ramp.elements[1].position = 0.45
    ramp.color_ramp.elements[1].color = hexrgb(ze)
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = strength
    if sstr > 0:
        bpy.ops.object.light_add(type="SUN")
        s = bpy.context.object
        s.data.energy = sstr
        s.data.color = hexrgb(scol)[:3]
        s.data.angle = 2.0 * D2R
        # winter sun: low, from the south (light travels toward +Y)
        s.rotation_euler = ((90 - elev) * D2R, 0, 20 * D2R)
    if time in ("night", "dusk"):
        bpy.ops.object.light_add(type="SUN")
        m = bpy.context.object
        m.data.energy = 0.25 if time == "night" else 0.5
        m.data.color = (0.6, 0.7, 1.0)
        m.rotation_euler = (50 * D2R, 0, 140 * D2R)


# ------------------------------------------------------------------ waterfront world

BRICKS = ["#7b3b2b", "#8a4733", "#6a3427", "#94563c", "#5e3a2e", "#7f5140"]
STEEL = "#3b4540"


def tenements(rnd, night):
    x = -130.0
    k = 0
    win_lit = mat("winlit", "#ffcf7a", emit="#ffb85a", es=3.0) if night else None
    while x < 130:
        w = rnd.uniform(8, 13)
        h = rnd.choice([12.5, 14, 15.5, 17])
        c = rnd.choice(BRICKS)
        y0 = -9.0
        box(f"bld{k}", (w - 0.3, 12, h), (x + w / 2, y0 - 6, 0), mat("brick" + c, c, 0.9, noise=0.25, bump=0.15),
            origin="bottom")
        box(f"cor{k}", (w - 0.1, 0.6, 0.5), (x + w / 2, y0 + 0.1, h - 0.3), mat("stone", "#b9ab95", 0.8),
            origin="bottom")
        floors = int((h - 3) // 3.1)
        cols = max(2, int(w // 2.6))
        for fi in range(floors):
            for ci in range(cols):
                wx = x + (ci + 0.5) * (w - 0.3) / cols + 0.15
                wz = 3.4 + fi * 3.1
                lit = win_lit is not None and rnd.random() < 0.45
                box(f"w{k}_{fi}_{ci}", (1.0, 0.12, 1.6), (wx, y0 + 0.02, wz),
                    win_lit if lit else mat("win", "#1c2329", 0.15, metal=0.2), origin="bottom")
                box(f"ws{k}_{fi}_{ci}", (1.25, 0.25, 0.12), (wx, y0 + 0.08, wz - 0.06), mat("stone", "#b9ab95", 0.8))
        # shopfront at street level
        box(f"shop{k}", (w - 1.2, 0.15, 2.4), (x + w / 2, y0 + 0.03, 0.4),
            mat("shopwin", "#2a3a3a", 0.1, metal=0.3), origin="bottom")
        box(f"awn{k}", (w - 1.0, 1.4, 0.15), (x + w / 2, y0 + 0.7, 3.0),
            mat("awn" + str(k % 3), ["#556b4a", "#7a2f2a", "#3e4f6a"][k % 3], 0.8), rot=(-12 * D2R, 0, 0))
        x += w
        k += 1
    # distant city & Copp's Hill silhouettes (aerial-perspective tint)
    for i in range(26):
        bx = rnd.uniform(-160, 160)
        bh = rnd.uniform(14, 34)
        box(f"far{i}", (rnd.uniform(10, 22), 10, bh), (bx, rnd.uniform(-45, -70), 0),
            mat("far", "#8d8a86" if not night else "#20232c", 1.0), origin="bottom")
    box("steeple", (3, 3, 46), (-55, -60, 0), mat("far2", "#9a958f" if not night else "#20232c", 1.0), origin="bottom")


def el_railway(state, rnd, cols_store):
    m = mat("steel", STEEL, 0.55, metal=0.6, noise=0.2)
    for i, x in enumerate(np.arange(-126, 127, 9.0)):
        for y in (-3.6, 1.6):
            c = cyl(f"elc{i}_{y}", 0.22, 6.6, (x, y, 0), m, verts=8, origin="bottom")
            cols_store.append(c)
        box(f"elx{i}", (0.5, 6.0, 0.6), (x, -1.0, 6.5), m)
    for y in (-3.2, -1.0, 1.2):
        box(f"elg{y}", (256, 0.45, 0.9), (0, y, 7.1), m)
    box("eldeck", (256, 5.6, 0.18), (0, -1.0, 7.65), mat("ties", "#3a2a1f", 0.9))
    for y in (-2.0, -0.6, 0.4, 1.8):
        box(f"elr{y}", (256, 0.08, 0.1), (0, y, 7.8), mat("rail", "#6b6b6b", 0.3, metal=0.9))
    # lattice suggestion on the outer girders
    for x in np.arange(-126, 126, 1.6):
        for y in (-3.45, 1.45):
            box(f"lat{x}_{y}", (0.06, 0.05, 1.0), (x, y, 7.1), m, rot=(0, 35 * D2R, 0))


def freight(rnd, cars):
    rail = mat("rail", "#6b6b6b", 0.3, metal=0.9)
    for y in (7.9, 9.3):
        box(f"fr{y}", (260, 0.1, 0.12), (0, y, 0.06), rail)
    for x in np.arange(-130, 130, 0.9):
        box(f"tie{x}", (0.25, 2.4, 0.08), (x, 8.6, 0.02), mat("tie", "#4a3a2c", 0.95))
    for i, x in enumerate((-31, -18.5, 21, 33.5)):
        root = empty(f"car{i}", (x, 8.6, 0))
        col = rnd.choice(["#6e2f22", "#5b3a2a", "#7a4b2b"])
        box(f"carb{i}", (11, 2.9, 3.0), (0, 0, 1.0), mat("car" + col, col, 0.85, noise=0.2), origin="bottom", parent=root)
        box(f"carr{i}", (11.3, 3.1, 0.25), (0, 0, 4.0), mat("carroof", "#3a2a22", 0.8), origin="bottom", parent=root)
        for wx in (-4, -2.8, 2.8, 4):
            for wy in (-1.3, 1.3):
                cyl(f"cw{i}{wx}{wy}", 0.45, 0.2, (wx, wy, 0.5), mat("iron", "#222", 0.5, metal=0.8),
                    rot=(90 * D2R, 0, 0), parent=root, verts=12)
        cars.append(root)


def firehouse(rnd):
    root = empty("firehouse", (-38, 18, 0))
    m = mat("fbrick", "#8b3a2c", 0.9, noise=0.25, bump=0.15)
    box("fh", (12, 10, 9), (0, 0, 0), m, origin="bottom", parent=root)
    box("fhr", (12.6, 10.6, 0.6), (0, 0, 9), mat("stone", "#b9ab95", 0.8), origin="bottom", parent=root)
    box("fht", (3, 3, 6), (4, 3, 9.6), m, origin="bottom", parent=root)
    for dx in (-3, 2):
        box(f"fhd{dx}", (3.2, 0.2, 4.2), (dx, -5.05, 0), mat("fdoor", "#5a2018", 0.6), origin="bottom", parent=root)
    for dx in (-4, -1, 2, 5):
        box(f"fhw{dx}", (1.2, 0.2, 1.8), (dx, -5.05, 5.6), mat("win", "#1c2329", 0.15, metal=0.2), origin="bottom",
            parent=root)
    return root


def ship(name, x, y, rnd, masts=3, length=58, color="#1f2326", funnel=False):
    root = empty(name, (x, y, -1.4))
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= length
        v.co.y *= 9
        v.co.z *= 5
        taper = 1 - max(0, abs(v.co.x) / (length / 2) - 0.6) * 1.6
        v.co.y *= max(0.15, taper) if v.co.z < 0 else max(0.3, taper)
        v.co.z += 1.5
    mesh_obj(name + "hull", bm, mat("hull" + color, color, 0.5), root)
    box(name + "deck", (length * 0.9, 7.6, 0.3), (0, 0, 4.0), mat("deck", "#8a6a48", 0.8), parent=root)
    box(name + "stripe", (length * 0.92, 9.1, 0.5), (0, 0, 3.2), mat("white", "#e6e2d8", 0.6), parent=root)
    for i in range(masts):
        mx = (i - (masts - 1) / 2) * length / (masts + 0.6)
        cyl(name + f"m{i}", 0.3, 30, (mx, 0, 4), mat("mast", "#4a3626", 0.7), origin="bottom", parent=root, verts=8)
        for k, zz in enumerate((14, 21, 27)):
            cyl(name + f"y{i}{k}", 0.15, 14 - k * 3, (mx, 0, zz), mat("mast", "#4a3626", 0.7),
                rot=(90 * D2R, 0, 0), parent=root, verts=6)
    if funnel:
        cyl(name + "fun", 1.4, 7, (length * 0.1, 0, 4), mat("funnel", "#2b2b2b", 0.6), origin="bottom", parent=root)
        box(name + "bridge", (8, 6, 4), (length * 0.3, 0, 4), mat("white", "#e6e2d8", 0.6), origin="bottom", parent=root)
    return root


def horse_cart(name, x, y, face, rnd):
    root = empty(name, (x, y, 0))
    root.rotation_euler.z = face * D2R
    hc = rnd.choice(["#4a2f1e", "#2b211b", "#6b4a2e"])
    hm = mat("horse" + hc, hc, 0.7)
    body = box(name + "hb", (0.7, 1.9, 0.8), (0, -2.2, 1.35), hm, parent=root, bevel=0.15)
    box(name + "hn", (0.35, 0.6, 0.9), (0, -3.1, 1.85), hm, rot=(-35 * D2R, 0, 0), parent=root, bevel=0.1)
    box(name + "hh", (0.3, 0.75, 0.35), (0, -3.5, 2.2), hm, rot=(20 * D2R, 0, 0), parent=root, bevel=0.1)
    legs = []
    for lx in (-0.22, 0.22):
        for ly in (-2.9, -1.5):
            p = empty(name + f"hp{lx}{ly}", (lx, ly, 1.1), root)
            cyl(name + f"hl{lx}{ly}", 0.08, 1.1, (0, 0, 0), hm, origin="top", parent=p, verts=6)
            legs.append(p)
    cm = mat("cart", "#6a4c32", 0.85)
    box(name + "c", (1.8, 2.8, 0.8), (0, 0.6, 1.0), cm, parent=root)
    box(name + "load", (1.6, 2.4, 0.7), (0, 0.6, 1.75), mat("barrel", "#5a3b22", 0.8), parent=root, bevel=0.1)
    for wx in (-1.0, 1.0):
        cyl(name + f"w{wx}", 0.55, 0.12, (wx, 0.6, 0.55), mat("iron", "#222", 0.5, metal=0.8),
            rot=(0, 90 * D2R, 0), parent=root, verts=14)
    return root, legs, body


# ------------------------------------------------------------------ the tank

def tank(state, rnd, nseg=24):
    """Returns (panels, root). Panels are separate curved plates so the tank can burst."""
    root = empty("tank", TANK)
    col = {"new": "#8b9196", "test": "#8b9196", "leaking": "#8b9196"}.get(state, "#5a3a22")
    m = mat("tank" + col, col, 0.45, metal=0.55, noise=0.15)
    if state == "test":
        m = mat("tankx", "#9aa3a8", 0.3, metal=0.3, alpha=0.28)
    panels = []
    for i in range(nseg):
        a0, a1 = 2 * math.pi * i / nseg, 2 * math.pi * (i + 1) / nseg
        am = (a0 + a1) / 2
        piv = empty(f"pp{i}", (TANK_R * math.cos(am), TANK_R * math.sin(am), 0), root)
        bm = bmesh.new()
        steps = 3
        rows = []
        for zi in range(6):
            z = TANK_H * zi / 5
            row = []
            for s in range(steps + 1):
                a = a0 + (a1 - a0) * s / steps
                row.append(bm.verts.new((TANK_R * math.cos(a) - piv.location.x,
                                         TANK_R * math.sin(a) - piv.location.y, z)))
            rows.append(row)
        for zi in range(5):
            for s in range(steps):
                bm.faces.new((rows[zi][s], rows[zi][s + 1], rows[zi + 1][s + 1], rows[zi + 1][s]))
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.12)
        p = mesh_obj(f"panel{i}", bm, m, piv)
        for f in p.data.polygons:
            f.use_smooth = True
        panels.append((piv, am))
    rm = mat("rivet", "#3a2a1e" if col == "#5a3a22" else "#6f757a", 0.5, metal=0.6)
    if state != "test":
        for k in range(1, 6):
            cyl(f"ring{k}", TANK_R + 0.06, 0.12, (0, 0, TANK_H * k / 5), rm, verts=64, parent=root, cap=False)
    roof = cyl("roof", TANK_R + 0.3, 2.2, (0, 0, TANK_H), m if state != "test" else mat("roofx", "#7a8288", 0.4),
               origin="bottom", r2=0.8, verts=48, parent=root)
    # ladder + walkway toward the street
    for k in range(int(TANK_H / 0.4)):
        box(f"lad{k}", (0.6, 0.05, 0.05), (-2, -TANK_R - 0.25, 0.3 + k * 0.4), rm, parent=root)
    if state in ("leaking", "painting"):
        lm = mat("molasses", "#4a220a", 0.18)
        for i in range(64):
            a = rnd.uniform(195, 345) * D2R
            z0 = rnd.choice([TANK_H * k / 5 for k in range(1, 5)])
            ln = rnd.uniform(1.5, z0)
            box(f"streak{i}", (rnd.uniform(0.25, 0.7), 0.06, ln),
                ((TANK_R + 0.07) * math.cos(a), (TANK_R + 0.07) * math.sin(a), z0 - ln), lm,
                rot=(0, 0, a + 90 * D2R), origin="bottom", parent=root)
        sphere("puddle", 1.0, (TANK_R * math.cos(260 * D2R), TANK_R * math.sin(260 * D2R) - 0.6, 0.0),
               lm, parent=root, scale=(3.5, 1.6, 0.04))
    if state == "painting":
        # lower half already brown, scaffold for the painter
        cyl("paintedband", TANK_R + 0.05, TANK_H * 0.48, (0, 0, 0), mat("brownpaint", "#5a3a22", 0.5, metal=0.2),
            origin="bottom", verts=96, parent=root, cap=False)
        sm = mat("plank", "#7a5a3a", 0.85)
        a = 285 * D2R
        bx, by = (TANK_R + 0.9) * math.cos(a), (TANK_R + 0.9) * math.sin(a)
        box("scaf", (5, 1.1, 0.12), (bx, by, 3.9), sm, rot=(0, 0, a + 90 * D2R), parent=root)
        for dx in (-2.3, 2.3):
            box(f"scafp{dx}", (0.12, 0.12, 4.0), (bx + dx * math.cos(a + 90 * D2R), by + dx * math.sin(a + 90 * D2R), 0),
                sm, origin="bottom", parent=root)
    if state == "test":
        cyl("water", TANK_R - 0.15, 0.15, (0, 0, 0.0), mat("testwater", "#3f8fb5", 0.05, alpha=0.75),
            origin="bottom", verts=64, parent=root)
        # a "full test" ghost line: what a proper water test would have reached
        cyl("ghost", TANK_R + 0.2, 0.05, (0, 0, TANK_H - 0.3), mat("ghost", "#9fe0ff", emit="#9fe0ff", es=4.0),
            verts=96, parent=root, cap=False)
        cyl("level", TANK_R + 0.2, 0.05, (0, 0, 0.15), mat("lvl", "#ffcf4a", emit="#ffcf4a", es=6.0),
            verts=96, parent=root, cap=False)
    # pipeline to the wharf
    pm = mat("pipe", "#3d3a36", 0.5, metal=0.6)
    cyl("pipe", 0.35, HARBOR_Y - TANK.y - TANK_R + 4, (6, TANK.y + TANK_R - 2 + (HARBOR_Y - TANK.y - TANK_R + 4) / 2, 1.2),
        pm, rot=(90 * D2R, 0, 0), verts=10)
    return panels, root


# ------------------------------------------------------------------ molasses flood surface

class Flood:
    """A height-field sheet over the waterfront, driven by flood progress tau in [0, 1]."""

    def __init__(self, x0=-90, x1=90, y0=-8.9, y1=HARBOR_Y - 0.3, step=0.75):
        xs = np.arange(x0, x1 + 1e-6, step)
        ys = np.arange(y0, y1 + 1e-6, step)
        self.nx, self.ny = len(xs), len(ys)
        X, Y = np.meshgrid(xs, ys)
        self.X, self.Y = X.ravel(), Y.ravel()
        self.r = np.hypot(self.X - TANK.x, self.Y - TANK.y)
        ang = np.arctan2(self.Y - TANK.y, self.X - TANK.x)
        rng = np.random.default_rng(4)
        # direction bias: the street (south) and along it flow farther than into the wharf
        self.reach = 1.0 + 0.25 * np.cos(ang + math.pi / 2) + 0.08 * np.sin(3 * ang + 1.3)
        self.ph = rng.uniform(0, 6.28, 4)
        me = bpy.data.meshes.new("flood")
        verts = np.zeros((self.nx * self.ny, 3), np.float32)
        verts[:, 0], verts[:, 1] = self.X, self.Y
        faces = []
        for j in range(self.ny - 1):
            for i in range(self.nx - 1):
                a = j * self.nx + i
                faces.append((a, a + 1, a + 1 + self.nx, a + self.nx))
        me.from_pydata(verts.tolist(), [], faces)
        me.materials.append(mat("molasses_sheet", "#5a2a0c", 0.2, bump=0.12, noise=0.25))
        for p in me.polygons:
            p.use_smooth = True
        self.obj = link(bpy.data.objects.new("flood", me))
        self.co = np.zeros(self.nx * self.ny * 3, np.float32)
        self.tau_at = {}
        self.slow = 1.0
        flood_ref = self

        def handler(scene, *args):
            f = scene.frame_current
            if f in flood_ref.tau_at:
                flood_ref.set(flood_ref.tau_at[f], f / FPS * flood_ref.slow)
        bpy.app.handlers.frame_change_pre.append(handler)
        bpy.app.handlers.render_pre.append(handler)

    @staticmethod
    def front(tau):
        return TANK_R * 0.6 + 78 * (1 - (1 - min(1.0, tau)) ** 2.3)

    def heights(self, tau, t):
        R = self.front(tau) * self.reach
        crest = 7.6 * (1 - tau) ** 1.4 + 0.5
        sheet = 0.35 + 1.6 * (1 - tau) ** 2
        width = 3.0 + 7 * tau
        r = self.r
        inside = r < R
        z = np.where(inside, sheet * (1 - 0.35 * np.clip(r / np.maximum(R, 1), 0, 1)), -0.6)
        z = z + np.where(inside, crest * np.exp(-((R - r) / width) ** 2), 0.0)
        # collapsing column where the tank stood
        col = max(0.0, 15.2 * (1 - tau * 7))
        z = z + col * np.exp(-(r / (TANK_R * (1 + tau * 3))) ** 10)
        # surface churn
        churn = (0.25 * (1 - tau) + 0.05) * (np.sin(0.7 * self.X + 2.1 * t + self.ph[0]) *
                                              np.sin(0.6 * self.Y - 1.7 * t + self.ph[1]))
        z = z + np.where(inside, churn, 0.0)
        # leading-edge bulge gets steeper (the "wall")
        z = np.where(inside & (R - r < 1.2), z * (0.6 + 0.4 * (R - r) / 1.2), z)
        return z

    def set(self, tau, t):
        z = self.heights(tau, t) if tau >= 0 else np.full(self.X.shape, -0.6)
        self.co[0::3], self.co[1::3], self.co[2::3] = self.X, self.Y, z
        me = self.obj.data
        me.vertices.foreach_set("co", self.co)
        me.update()


def static_flood(depth_near=0.6, depth_far=0.12, extent=70):
    """The settled flood (aftermath): a low glossy sheet with lumps and wreckage."""
    f = Flood(step=1.2)
    z = np.where(f.r < extent * f.reach, depth_far + (depth_near - depth_far) * np.exp(-f.r / 25)
                 + 0.06 * np.sin(0.9 * f.X) * np.sin(0.8 * f.Y), -0.6)
    co = np.zeros(f.nx * f.ny * 3, np.float32)
    co[0::3], co[1::3], co[2::3] = f.X, f.Y, z
    f.obj.data.vertices.foreach_set("co", co)
    f.obj.data.update()
    return f


# ------------------------------------------------------------------ people

PALETTE = {
    "coat": ["#2e2a26", "#3d3a35", "#4a3b2c", "#2a3240", "#3b4033", "#5a4632", "#262626", "#4d4a44"],
    "skin": ["#e0b394", "#c99a7a", "#a8765a", "#e8c2a6", "#8a5a42"],
    "hat": ["#1f1d1b", "#3a3530", "#2c2a2a", "#4a4036"],
    "dress": ["#3a2f3f", "#2e3a4a", "#4a2e2e", "#36402e"],
}

CAST = {  # named characters: fixed specs so they look the same in every shot
    "jell": dict(h=1.78, coat="#23252a", pants="#23252a", skin="#e0b394", hat="bowler", hatc="#141414",
                 mustache=True, long_coat=False, vest="#5a4a3a"),
    "ogden": dict(h=1.82, coat="#4a4d52", pants="#3f4246", skin="#e8c2a6", hat="none", glasses=True,
                  vest="#2c2c2c"),
    "lawyer": dict(h=1.74, coat="#2d2a26", pants="#2d2a26", skin="#d8aa8a", hat="none", mustache=True),
    "witness": dict(h=1.70, coat="#4a3b2c", pants="#3a3027", skin="#c99a7a", hat="cap", hatc="#3a3530"),
    "worker1": dict(h=1.76, coat="#3b4033", pants="#2e2a26", skin="#c99a7a", hat="cap", hatc="#2c2a2a"),
    "worker2": dict(h=1.72, coat="#4a3b2c", pants="#2a3240", skin="#e0b394", hat="cap", hatc="#3a3530"),
    "painter": dict(h=1.75, coat="#c9c0ae", pants="#7a6a55", skin="#e8c2a6", hat="cap", hatc="#c9c0ae"),
    "neighbor1": dict(h=1.62, coat="#2e3a4a", pants="#2e3a4a", skin="#e0b394", hat="scarf", hatc="#6a2e2e",
                      skirt=True),
    "neighbor2": dict(h=1.74, coat="#3d3a35", pants="#2e2a26", skin="#c99a7a", hat="cap", hatc="#1f1d1b"),
    "child1": dict(h=1.32, coat="#5a4632", pants="#3a3027", skin="#e0b394", hat="cap", hatc="#3a3530"),
    "child2": dict(h=1.30, coat="#4a2e2e", pants="#36402e", skin="#e8c2a6", hat="scarf", hatc="#2e3a4a",
                   skirt=True),
}


def random_spec(rnd, kind="civ"):
    if kind == "cadet":
        return dict(h=rnd.uniform(1.68, 1.82), coat="#1b2236", pants="#1b2236", skin=rnd.choice(PALETTE["skin"]),
                    hat="sailor", hatc="#f0eee8")
    if kind == "rescuer":
        r = rnd.random()
        if r < 0.3:
            return dict(h=rnd.uniform(1.7, 1.85), coat="#1b2236", pants="#1b2236", skin=rnd.choice(PALETTE["skin"]),
                        hat="sailor", hatc="#f0eee8")
        if r < 0.55:
            return dict(h=rnd.uniform(1.7, 1.85), coat="#1d1d1f", pants="#1d1d1f", skin=rnd.choice(PALETTE["skin"]),
                        hat="helmet", hatc="#2a2a2a", long_coat=True)
        if r < 0.7:
            return dict(h=rnd.uniform(1.6, 1.75), coat="#e9e6df", pants="#3a3a3a", skin=rnd.choice(PALETTE["skin"]),
                        hat="scarf", hatc="#e9e6df", skirt=True, armband=True)
    female = rnd.random() < 0.35
    return dict(h=rnd.uniform(1.58, 1.7) if female else rnd.uniform(1.66, 1.86),
                coat=rnd.choice(PALETTE["dress"] if female else PALETTE["coat"]),
                pants=rnd.choice(PALETTE["coat"]), skin=rnd.choice(PALETTE["skin"]),
                hat=("scarf" if female and rnd.random() < 0.6 else ("none" if female else rnd.choice(["cap", "cap", "bowler", "none"]))),
                hatc=rnd.choice(PALETTE["hat"] + ["#6a2e2e", "#2e3a4a"]) if female else rnd.choice(PALETTE["hat"]),
                skirt=female, long_coat=(not female and rnd.random() < 0.5), mustache=(not female and rnd.random() < 0.3))


class Person:
    def __init__(self, name, spec, loc=(0, 0, 0)):
        s = spec["h"] / 1.78
        self.s = s
        self.root = empty(name, loc)
        coat = mat("coat" + spec["coat"], spec["coat"], 0.85, noise=0.15)
        pants = mat("pants" + spec.get("pants", "#2e2a26"), spec.get("pants", "#2e2a26"), 0.85)
        skin = mat("skin" + spec["skin"], spec["skin"], 0.55)
        dark = mat("dark", "#141210", 0.4)
        self.legs = []
        for side in (-1, 1):
            p = empty(f"{name}_hip{side}", (0.1 * s * side, 0, 0.93 * s), self.root)
            cyl(f"{name}_leg{side}", 0.075 * s, 0.9 * s, (0, 0, 0), pants, origin="top", parent=p, verts=8, r2=0.06 * s)
            box(f"{name}_shoe{side}", (0.11 * s, 0.26 * s, 0.08 * s), (0, -0.05 * s, -0.9 * s), dark, parent=p,
                bevel=0.02)
            self.legs.append(p)
        self.body = empty(f"{name}_body", (0, 0, 0.93 * s), self.root)
        b = self.body
        box(f"{name}_torso", (0.4 * s, 0.24 * s, 0.6 * s), (0, 0, 0.0), coat, origin="bottom", parent=b, bevel=0.05 * s)
        if spec.get("vest"):
            box(f"{name}_vest", (0.2 * s, 0.02, 0.35 * s), (0, -0.125 * s, 0.22 * s), mat("vest" + spec["vest"], spec["vest"], 0.7),
                origin="bottom", parent=b)
            box(f"{name}_shirt", (0.08 * s, 0.025, 0.2 * s), (0, -0.13 * s, 0.38 * s), mat("shirt", "#e8e4da", 0.7),
                origin="bottom", parent=b)
        if spec.get("skirt"):
            cyl(f"{name}_skirt", 0.2 * s, 0.82 * s, (0, 0, 0.05 * s), coat, origin="top", r2=0.32 * s, parent=b, verts=12)
        elif spec.get("long_coat"):
            box(f"{name}_tail", (0.42 * s, 0.26 * s, 0.42 * s), (0, 0.0, 0.02 * s), coat, origin="top", parent=b,
                bevel=0.04 * s)
        if spec.get("armband"):
            sphere(f"{name}_cross", 0.05 * s, (0.0, -0.125 * s, 0.42 * s), mat("red", "#b3201c", 0.6), parent=b,
                   scale=(1, 0.2, 1))
        self.arms = []
        for side in (-1, 1):
            p = empty(f"{name}_sh{side}", (0.24 * s * side, 0, 0.55 * s), b)
            cyl(f"{name}_arm{side}", 0.06 * s, 0.6 * s, (0, 0, 0), coat, origin="top", parent=p, verts=8, r2=0.05 * s)
            sphere(f"{name}_hand{side}", 0.05 * s, (0, 0, -0.63 * s), skin, parent=p, seg=8)
            self.arms.append(p)
        self.head = empty(f"{name}_neck", (0, 0, 0.62 * s), b)
        h = self.head
        cyl(f"{name}_neckc", 0.05 * s, 0.08 * s, (0, 0, 0.0), skin, origin="bottom", parent=h, verts=8)
        sphere(f"{name}_head", 0.11 * s, (0, 0, 0.18 * s), skin, parent=h, seg=14, scale=(0.92, 1.0, 1.12))
        for side in (-1, 1):
            sphere(f"{name}_eye{side}", 0.014 * s, (0.04 * s * side, -0.098 * s, 0.2 * s), dark, parent=h, seg=6)
        sphere(f"{name}_nose", 0.02 * s, (0, -0.11 * s, 0.17 * s), skin, parent=h, seg=6)
        if spec.get("mustache"):
            box(f"{name}_mus", (0.07 * s, 0.02 * s, 0.015 * s), (0, -0.108 * s, 0.14 * s), mat("hair", "#2a1d14", 0.8),
                parent=h)
        if spec.get("glasses"):
            for side in (-1, 1):
                cyl(f"{name}_gl{side}", 0.022 * s, 0.005, (0.04 * s * side, -0.112 * s, 0.2 * s),
                    mat("rim", "#111", 0.3, metal=0.8), rot=(90 * D2R, 0, 0), parent=h, verts=10, cap=False)
        hc = mat("hat" + spec.get("hatc", "#1f1d1b"), spec.get("hatc", "#1f1d1b"), 0.7)
        hat = spec.get("hat", "none")
        if hat == "cap":
            cyl(f"{name}_cap", 0.12 * s, 0.06 * s, (0, 0.005, 0.28 * s), hc, parent=h, verts=12, r2=0.13 * s)
            box(f"{name}_brim", (0.16 * s, 0.09 * s, 0.015 * s), (0, -0.11 * s, 0.26 * s), hc, parent=h)
        elif hat == "bowler":
            sphere(f"{name}_bowl", 0.115 * s, (0, 0, 0.27 * s), hc, parent=h, scale=(1, 1, 0.8))
            cyl(f"{name}_bbrim", 0.16 * s, 0.012 * s, (0, 0, 0.255 * s), hc, parent=h, verts=16)
        elif hat == "sailor":
            cyl(f"{name}_sail", 0.12 * s, 0.07 * s, (0, 0, 0.28 * s), hc, parent=h, verts=14)
        elif hat == "helmet":
            sphere(f"{name}_helm", 0.13 * s, (0, 0.01, 0.26 * s), hc, parent=h, scale=(1, 1.25, 0.75))
        elif hat == "scarf":
            sphere(f"{name}_scarf", 0.125 * s, (0, 0.015, 0.2 * s), hc, parent=h, scale=(0.98, 1.0, 1.12))
        else:
            sphere(f"{name}_hair", 0.113 * s, (0, 0.012, 0.21 * s), mat("hair", "#2a1d14", 0.8), parent=h,
                   scale=(0.95, 1.0, 1.0))
        self.prop = None

    def key(self, f, loc, face, act, t, phase=0.0, look=0.0):
        s = self.s
        r = self.root
        r.location = loc
        r.rotation_euler = (0, 0, face * D2R)
        L, R = self.legs
        aL, aR = self.arms
        b = self.body
        sw = 0.0
        bob = 0.0
        lean = 0.0
        armL = armR = (0.0, 0.0)
        legspread = 0.0
        bz = 0.93 * s
        if act in ("walk", "wade", "run", "flee"):
            hz = {"walk": 1.8, "wade": 1.0, "run": 3.0, "flee": 3.2}[act]
            amp = {"walk": 24, "wade": 16, "run": 42, "flee": 46}[act]
            sw = math.sin(2 * math.pi * hz * t / 2 + phase) * amp
            bob = abs(math.sin(2 * math.pi * hz * t / 2 + phase)) * (0.03 if act in ("walk", "wade") else 0.07) * s
            lean = {"walk": 3, "wade": 10, "run": 12, "flee": 14}[act]
            armL, armR = (-sw * 0.9, 0), (sw * 0.9, 0)
            if act == "flee":
                armL, armR = (-sw * 0.9 - 20, -15), (sw * 0.9 - 20, 15)
        elif act == "point":
            armR = (-100, 10)
            armL = (5 * math.sin(t), 0)
        elif act == "paint":
            armR = (-130 + 25 * math.sin(t * 4), 5)
            armL = (-20, 0)
        elif act == "gather":
            k = 0.5 + 0.5 * math.sin(t * 1.6 + phase)
            lean = 55 * k
            armL, armR = (-60 * k, 0), (-70 * k, 0)
            legspread = 20 * k
            bz = 0.93 * s - 0.25 * s * k
        elif act == "write":
            armR = (-55 + 6 * math.sin(t * 5), 10)
            armL = (-50, -10)
            lean = 14
        elif act == "sit":
            bz = 0.48 * s
            legspread = 0
            L.rotation_euler = R.rotation_euler = (-85 * D2R, 0, 0)
            armL, armR = (-40, 0), (-35 + 8 * math.sin(t * 2 + phase), 0)
        elif act == "carry":
            hz = 1.4
            sw = math.sin(2 * math.pi * hz * t / 2 + phase) * 20
            armL = armR = (-70, 0)
            lean = 6
        elif act in ("idle", "stand"):
            armL = (3 * math.sin(t * 0.8 + phase), 0)
            armR = (-3 * math.sin(t * 0.8 + phase), 0)
        if act != "sit":
            L.rotation_euler = ((sw + legspread) * D2R, 0, 0)
            R.rotation_euler = ((-sw + legspread) * D2R, 0, 0)
        b.location = (0, 0, bz + bob)
        b.rotation_euler = (lean * D2R, 0, 0)
        aL.rotation_euler = (armL[0] * D2R, armL[1] * D2R, 0)
        aR.rotation_euler = (armR[0] * D2R, armR[1] * D2R, 0)
        breath = 0.01 * math.sin(t * 1.6 + phase)
        self.head.rotation_euler = ((breath * 20 - (lean * 0.4 if act in ("gather", "write") else 0)) * D2R, 0,
                                    look * D2R)
        for o in (r, L, R, b, aL, aR, self.head):
            for path in ("location", "rotation_euler"):
                o.keyframe_insert(path, frame=f)


def face_toward(d):
    return math.degrees(math.atan2(d.x, -d.y))


# ------------------------------------------------------------------ interiors

def room(w, d, h, wall, floor, rnd):
    wm = mat("wall" + wall, wall, 0.9, noise=0.1)
    fm = mat("floor" + floor, floor, 0.55, noise=0.3, bump=0.05)
    box("floor", (w, d, 0.1), (0, 0, -0.05), fm)
    box("ceil", (w, d, 0.1), (0, 0, h + 0.05), mat("ceil", "#d8d0bf", 0.9))
    box("wback", (w, 0.1, h), (0, d / 2, 0), wm, origin="bottom")
    box("wleft", (0.1, d, h), (-w / 2, 0, 0), wm, origin="bottom")
    box("wright", (0.1, d, h), (w / 2, 0, 0), wm, origin="bottom")
    box("wfront", (w, 0.1, h), (0, -d / 2 - 1.5, 0), wm, origin="bottom")
    pan = mat("panel", "#4a3020", 0.6, noise=0.2)
    box("wainb", (w, 0.12, 1.1), (0, d / 2 - 0.02, 0), pan, origin="bottom")
    box("wainl", (0.12, d, 1.1), (-w / 2 + 0.02, 0, 0), pan, origin="bottom")
    box("wainr", (0.12, d, 1.1), (w / 2 - 0.02, 0, 0), pan, origin="bottom")


def window_light(x, y, z, w, h, rot_z, energy=900, color="#fff1d8"):
    box("winpane" + str(x), (w, 0.05, h), (x, y, z), mat("winbright", "#ffffff", emit=color, es=0.55), rot=(0, 0, rot_z))
    bpy.ops.object.light_add(type="AREA", location=(x, y, z))
    L = bpy.context.object
    L.data.shape = "RECTANGLE"
    L.data.size, L.data.size_y = w, h
    L.data.energy = energy
    L.data.color = hexrgb(color)[:3]
    L.rotation_euler = (90 * D2R, 0, rot_z)
    return L


def lamp(x, y, z, energy=40, color="#ffcf8a"):
    sphere("lampbulb", 0.06, (x, y, z), mat("bulb", "#fff", emit=color, es=20))
    bpy.ops.object.light_add(type="POINT", location=(x, y, z))
    L = bpy.context.object
    L.data.energy = energy
    L.data.color = hexrgb(color)[:3]
    L.data.shadow_soft_size = 0.2


def paper_texture(kind, path):
    """Draw period-style paper props (plans, ledgers) with PIL; returns an image path."""
    from PIL import Image, ImageDraw
    if os.path.exists(path):
        return path
    im = Image.new("RGB", (1024, 768), (226, 214, 186) if kind != "blueprint" else (32, 64, 120))
    d = ImageDraw.Draw(im)
    ink = (60, 48, 36) if kind != "blueprint" else (215, 228, 245)
    if kind in ("blueprint", "plan"):
        cx, cy = 360, 400
        d.rectangle([cx - 200, cy - 260, cx + 200, cy + 260], outline=ink, width=4)
        for k in range(1, 6):
            yy = cy + 260 - k * 104
            d.line([cx - 200, yy, cx + 200, yy], fill=ink, width=2)
        d.ellipse([cx - 200, cy - 290, cx + 200, cy - 230], outline=ink, width=3)
        d.line([cx + 240, cy - 260, cx + 240, cy + 260], fill=ink, width=2)
        d.text((cx + 250, cy - 10), "50 FT", fill=ink)
        d.line([cx - 200, cy + 300, cx + 200, cy + 300], fill=ink, width=2)
        d.text((cx - 20, cy + 310), "90 FT", fill=ink)
        x0 = 640
        for i, s in enumerate(["HOOP STRESS", "P = w h", "t = P r / S", "S allow. = ...", "FACTOR OF SAFETY", "____ x ____", "",
                               "CHECKED BY: ______", "ENGINEER: ______"]):
            d.text((x0, 140 + i * 48), s, fill=ink)
    else:  # ledger
        for i in range(24):
            d.line([60, 60 + i * 28, 980, 60 + i * 28], fill=(150, 160, 190), width=1)
        d.line([700, 40, 700, 740], fill=(190, 90, 90), width=2)
        rnd = random.Random(2)
        for i in range(22):
            d.text((80, 66 + i * 28), "Molasses rec'd" if i % 3 == 0 else "Freight / storage", fill=ink)
            d.text((720, 66 + i * 28), f"{rnd.randint(1, 999):>4},{rnd.randint(100, 999)}", fill=ink)
    im.save(path)
    return path


def textured_plane(name, size, loc, img_path, rot=(0, 0, 0), rough=0.8):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(img_path)
    nt.links.new(tx.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    o.scale = (size[0], size[1], 1)
    o.data.materials.append(m)
    return o


def desk_props(rnd, cache):
    wood = mat("desk", "#5a3a22", 0.5, noise=0.2)
    box("desk", (1.8, 0.9, 0.06), (0, 0, 0.76), wood)
    for dx in (-0.8, 0.8):
        box(f"dleg{dx}", (0.15, 0.8, 0.74), (dx, 0, 0), wood, origin="bottom")
    textured_plane("ledger", (0.42, 0.3), (-0.25, -0.1, 0.795), paper_texture("ledger", os.path.join(cache, "ledger.png")))
    textured_plane("plans", (0.7, 0.5), (0.45, 0.05, 0.792), paper_texture("blueprint", os.path.join(cache, "blueprint.png")),
                   rot=(0, 0, -8 * D2R))
    cyl("lampbase", 0.08, 0.35, (-0.7, 0.2, 0.79), mat("brass", "#b08a3a", 0.3, metal=0.9), origin="bottom", verts=10)
    cyl("lampshade", 0.12, 0.12, (-0.7, 0.1, 1.12), mat("green", "#1f5a36", 0.3, emit="#3a8a5a", es=0.6),
        rot=(0, 90 * D2R, 0), verts=12)
    lamp(-0.7, 0.08, 1.05, 25)
    cyl("inkwell", 0.04, 0.06, (0.0, -0.25, 0.79), mat("ink", "#111", 0.2), origin="bottom", verts=8)


# ------------------------------------------------------------------ shot assembly

def merge_static(keep):
    """Join every static, unparented mesh into one object: thousands of windows/girders -> 1 draw sync."""
    keep = set(keep)
    objs = [o for o in bpy.context.scene.objects if o.type == "MESH" and o.parent is None and o.name not in keep
            and not o.name.startswith(("flood", "rv", "seal", "spray", "hose"))]
    if len(objs) < 2:
        return
    with bpy.context.temp_override(active_object=objs[0], selected_editable_objects=objs, object=objs[0]):
        bpy.ops.object.join()

def build(doc, shot, out_dir, nframes, still=False, samples=2):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _M.clear()
    sc = bpy.context.scene
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 0, nframes - 1
    rnd = random.Random(hash(shot["id"]) % 10000)
    wrnd = random.Random(1919)  # world layout seed: identical in every shot
    cache = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "cache", "doc")
    os.makedirs(cache, exist_ok=True)
    time = shot.get("time", "noon")
    setn = shot.get("set", "waterfront")
    state = shot.get("state", "painted")
    setup_world(time if setn == "waterfront" else "day")
    if setn != "waterfront":
        sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.08
        for o in list(bpy.data.objects):
            if o.type == "LIGHT" and o.data.type == "SUN":
                o.data.energy = 0.0
        bpy.ops.object.light_add(type="AREA", location=(-2.2, -2.4, 2.8))
        key = bpy.context.object
        key.data.size = 1.5
        key.data.energy = 260
        key.data.color = (1.0, 0.88, 0.72)
        key.rotation_euler = (55 * D2R, 0, -40 * D2R)
        bpy.ops.object.light_add(type="AREA", location=(2.5, 2.8, 2.6))
        rim = bpy.context.object
        rim.data.size = 1.0
        rim.data.energy = 160
        rim.data.color = (0.7, 0.8, 1.0)
        rim.rotation_euler = (-60 * D2R, 0, 140 * D2R)
    night = time in ("night", "dusk")
    animated = []          # callables f -> None run per frame before keyframing
    flood = None
    panels = []
    cars, cols, firehouse_root = [], [], None
    people = []

    def u_of(f):
        return f / max(1, nframes - 1)

    dur = nframes / FPS

    if setn == "waterfront":
        gm = mat("ground", "#57524a", 0.95, noise=0.35, bump=0.1)
        box("ground", (400, 51 + 80, 0.2), (0, -80 + (51 + 80) / 2 - 0.0 + 0.0 - 0.0, -0.1), gm)
        box("street", (400, 14, 0.04), (0, 0, 0.0), mat("cobble", "#4a4640", 0.85, noise=0.5, bump=0.35))
        box("walk", (400, 2.2, 0.18), (0, -8.0, 0.0), mat("walk", "#8a857a", 0.9, noise=0.2), origin="bottom")
        box("wharf", (400, HARBOR_Y - 9.5, 0.15), (0, 9.5 + (HARBOR_Y - 9.5) / 2, -0.06), mat("yard", "#5e584e", 0.95, noise=0.4, bump=0.1))
        box("seawall", (400, 1.2, 2.4), (0, HARBOR_Y, -2.3), mat("granite", "#77736c", 0.9, noise=0.3), origin="bottom")
        wc = "#4a2e14" if state == "harbor_brown" else ("#1c3940" if not night else "#0b1418")
        box("water", (600, 400, 0.1), (0, HARBOR_Y + 200, -1.5), mat("water" + wc, wc, 0.06, bump=0.25, noise=0.15))
        if state == "harbor_brown":
            box("water2", (600, 60, 0.1), (0, HARBOR_Y + 90, -1.48), mat("waterb", "#1c3940", 0.06, bump=0.25))
        box("pier", (32, 10, 0.4), (55, 47, -0.2), mat("pier", "#6a5038", 0.85, noise=0.3))
        tenements(wrnd, night)
        el_railway(state, wrnd, cols)
        freight(wrnd, cars)
        firehouse_root = firehouse(wrnd)
        ship("nantucket", 55, 57, wrnd, masts=3, length=52, color="#1d2124")
        for i, x in enumerate(np.arange(-120, 121, 18)):  # telegraph poles + street lamps
            cyl(f"pole{i}", 0.12, 9, (x + 4, 6.6, 0), mat("pole", "#4a3a2a", 0.9), origin="bottom", verts=6)
            box(f"xarm{i}", (0.1, 1.8, 0.12), (x + 4, 6.6, 8.6), mat("pole", "#4a3a2a", 0.9))
            cyl(f"lamp{i}", 0.06, 4.0, (x, -6.6, 0), mat("iron", "#222", 0.5, metal=0.8), origin="bottom", verts=6)
            sphere(f"lglobe{i}", 0.22, (x, -6.6, 4.1), mat("glow" if night else "glass",
                   "#fff2cc", 0.2, emit="#ffcf7a" if night else None, es=12 if night else 0))
        for i in range(14):  # barrels and crates on the wharf
            x, y = wrnd.uniform(-60, 70), wrnd.uniform(12, 40)
            if (Vector((x, y, 0)) - TANK).length < TANK_R + 2:
                continue
            if wrnd.random() < 0.5:
                cyl(f"barrel{i}", 0.35, 0.95, (x, y, 0), mat("barrel", "#5a3b22", 0.8), origin="bottom", verts=10)
            else:
                box(f"crate{i}", (1.0, 1.0, 0.9), (x, y, 0), mat("crate", "#7a5a3a", 0.9, noise=0.3), origin="bottom")
        if night:
            for i, x in enumerate((-16, 4)):
                bpy.ops.object.light_add(type="POINT", location=(x, -6.6, 4.0))
                pl = bpy.context.object
                pl.data.energy = 400
                pl.data.color = (1.0, 0.75, 0.45)

        burst_at = shot.get("burst_at")
        if state in ("new", "test", "leaking", "painting", "painted", "burst"):
            panels, troot = tank("painted" if state == "burst" else state, wrnd)
        if state == "burst":
            flood = Flood()
            rivets = []
            rm = mat("rivetfly", "#2a2420", 0.4, metal=0.7)
            for i in range(40):
                a = rnd.uniform(180, 360) * D2R
                z = rnd.uniform(1, TANK_H - 2)
                o = sphere(f"rv{i}", 0.06, (0, 0, -5), rm, seg=6)
                rivets.append((o, a, z, rnd.uniform(-0.12, 0.0)))

            def burst_anim(f):
                u = u_of(f)
                t = f / FPS
                k = (u - burst_at) / max(1e-3, 1 - burst_at)
                flood.tau_at[f] = max(0.0, k) * shot.get("tau_max", 0.45) if k > 0 else -1.0
                for piv, am in panels:
                    if k <= 0:
                        sh = 0.02 * math.sin(t * 40 + am * 7) * smooth((u - burst_at + 0.25) / 0.25)
                        piv.rotation_euler = (0, 0, 0)
                        piv.location = (TANK_R * math.cos(am) + sh, TANK_R * math.sin(am), 0)
                    else:
                        # front (street-side) plates fall outward hard; rear ones peel
                        out = 0.5 + 0.5 * math.cos(am + math.pi / 2)
                        fall = min(1.0, k * (1.5 + 2.5 * out)) * (70 + 20 * out)
                        d = Vector((math.cos(am), math.sin(am), 0))
                        piv.location = Vector((TANK_R * math.cos(am), TANK_R * math.sin(am), 0)) + d * (k * 14 * out)
                        piv.rotation_euler = (0, 0, 0)
                        axis = Vector((-math.sin(am), math.cos(am), 0))
                        piv.rotation_mode = "AXIS_ANGLE"
                        piv.rotation_axis_angle = (-fall * D2R, axis.x, axis.y, axis.z)
                    piv.keyframe_insert("location", frame=f)
                    if piv.rotation_mode == "AXIS_ANGLE":
                        piv.keyframe_insert("rotation_axis_angle", frame=f)
                for o, a, z, dt in rivets:
                    kk = (u - (burst_at + dt)) / 0.25
                    if 0 < kk < 1:
                        r_ = TANK_R + kk * 18
                        o.location = (TANK.x + r_ * math.cos(a), TANK.y + r_ * math.sin(a), z + 6 * kk - 14 * kk * kk)
                    else:
                        o.location = (0, 0, -5)
                    o.keyframe_insert("location", frame=f)
            animated.append(burst_anim)
        if state == "flood":
            flood = Flood()
            t0, t1 = shot.get("flood_t", [0.1, 0.9])
            # remnants of the tank: a few plates lying outward
            for i in range(7):
                a = (200 + i * 22) * D2R
                box(f"plate{i}", (5, 0.15, 3.0), (TANK.x + (TANK_R + 6 + i % 3) * math.cos(a),
                                                  TANK.y + (TANK_R + 6) * math.sin(a), 0.4), mat("tankp", "#5a3a22", 0.5, metal=0.5),
                    rot=(80 * D2R, 0, a + 90 * D2R))
            slow = 0.6 if shot.get("slowmo") else 1.0

            def flood_anim(f):
                u = u_of(f)
                tau = t0 + (t1 - t0) * u
                flood.tau_at[f] = tau
                flood.slow = slow
                R = Flood.front(tau)
                # firehouse knocked off its foundation as the front passes
                fr = (Vector((-38, 18, 0)) - TANK).length
                k = smooth((R - fr) / 10)
                firehouse_root.location = (-38 - 2.5 * k, 18 + 1.0 * k, 0.6 * k)
                firehouse_root.rotation_euler = (5 * k * D2R, -7 * k * D2R, 9 * k * D2R)
                firehouse_root.keyframe_insert("location", frame=f)
                firehouse_root.keyframe_insert("rotation_euler", frame=f)
                for c in cars:
                    cr = (c.location.xy - TANK.xy).length if f == 0 else c["r0"]
                    c["r0"] = cr
                    kk = smooth((R - cr) / 8)
                    d = (Vector(c["p0"]) - TANK).normalized() if "p0" in c else None
                    if "p0" not in c:
                        c["p0"] = tuple(c.location)
                        d = (Vector(c["p0"]) - TANK).normalized()
                    c.location = Vector(c["p0"]) + d * 6 * kk + Vector((0, 0, 0.5 * kk))
                    c.rotation_euler = (35 * kk * D2R * (1 if c.location.x > 0 else -1), 0, 20 * kk * D2R)
                    c.keyframe_insert("location", frame=f)
                    c.keyframe_insert("rotation_euler", frame=f)
                for col in cols:
                    if abs(col.location.x) < 16:
                        cr = (col.location.xy - TANK.xy).length
                        kk = smooth((R - cr) / 6)
                        col.rotation_euler = (-22 * kk * D2R, 6 * kk * D2R * (1 if col.location.x > 0 else -1), 0)
                        col.keyframe_insert("rotation_euler", frame=f)
            animated.append(flood_anim)
        if state in ("after", "harbor_brown"):
            static_flood(extent=72 if state == "after" else 70)
            firehouse_root.location = (-40.5, 19, 0.6)
            firehouse_root.rotation_euler = (5 * D2R, -7 * D2R, 9 * D2R)
            for c in cars:
                d = (c.location - TANK).normalized()
                c.location = c.location + d * 6 + Vector((0, 0, 0.4))
                c.rotation_euler = (30 * D2R * (1 if c.location.x > 0 else -1), 0, 20 * D2R)
            for col in cols:
                if abs(col.location.x) < 16:
                    col.rotation_euler = (-22 * D2R, 6 * D2R * (1 if col.location.x > 0 else -1), 0)
            wm = mat("wreck", "#4a3624", 0.8)
            for i in range(40):  # wreckage: planks, plates, barrels
                a = rnd.uniform(0, 2 * math.pi)
                r_ = rnd.uniform(TANK_R - 4, 50)
                x, y = TANK.x + r_ * math.cos(a), TANK.y + r_ * math.sin(a)
                if y < -8.5 or y > HARBOR_Y - 1:
                    continue
                if rnd.random() < 0.6:
                    box(f"plank{i}", (rnd.uniform(1.5, 4), 0.25, 0.08), (x, y, 0.45), wm,
                        rot=(rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), rnd.uniform(0, 3.1)))
                else:
                    box(f"plate{i}", (rnd.uniform(2, 5), 0.12, rnd.uniform(1.5, 3)), (x, y, 0.5),
                        mat("tankp", "#5a3a22", 0.5, metal=0.5), rot=(rnd.uniform(1.2, 1.5), 0, rnd.uniform(0, 3.1)))
            # what is left of the tank: a jagged ring stump
            for i in range(24):
                a = 2 * math.pi * i / 24
                if 0.2 < math.sin(a) or rnd.random() < 0.5:
                    box(f"stump{i}", (3.6, 0.15, rnd.uniform(0.6, 2.6)), (TANK.x + TANK_R * math.cos(a), TANK.y + TANK_R * math.sin(a), 0),
                        mat("tankp", "#5a3a22", 0.5, metal=0.5), rot=(0, 0, a + 90 * D2R), origin="bottom")
        for a in shot.get("actors", []):
            if a.get("train"):
                trm = mat("train", "#3d5a3a", 0.6, noise=0.2)
                tr = empty("train", (-90, -1.0, 7.8))
                for k in range(3):
                    box(f"tc{k}", (14, 2.9, 3.0), (k * 14.6, 0, 0), trm, origin="bottom", parent=tr, bevel=0.1)
                    for wx in range(4):
                        box(f"tw{k}{wx}", (1.2, 0.05, 0.9), (k * 14.6 - 5 + wx * 3.2, -1.47, 1.4),
                            mat("win", "#1c2329", 0.15, metal=0.2), parent=tr)

                def train_anim(f, tr=tr):
                    tr.location.x = -90 + 9.0 * f / FPS
                    tr.keyframe_insert("location", frame=f)
                animated.append(train_anim)
            if a.get("tanker"):
                ship("tanker", 18, 52, wrnd, masts=2, length=60, color="#2a2522", funnel=True)
                hose = cyl("hose", 0.25, 12, (12, 45.5, 1.0), mat("pipe", "#3d3a36", 0.5, metal=0.6),
                           rot=(80 * D2R, 0, 0), verts=8)
            if a.get("fireboat"):
                fb = ship("fireboat", -22, 52, wrnd, masts=0, length=18, color="#7a1f1a", funnel=True)
                spray = cyl("spray", 0.05, 16, (-22, 46, 6), mat("spray", "#d8eef5", 0.1, alpha=0.35),
                            r2=1.4, rot=(-70 * D2R, 0, 0), verts=12)

                def spray_anim(f, spray=spray):
                    spray.scale = (1 + 0.1 * math.sin(f), 1 + 0.1 * math.sin(f * 1.3), 1)
                    spray.keyframe_insert("scale", frame=f)
                animated.append(spray_anim)
    elif setn == "office":
        room(6.5, 6.5, 3.3, "#6f6a58", "#5a4030", rnd)
        desk_props(rnd, cache)
        box("chair", (0.5, 0.5, 0.48), (0, 0.65, 0), mat("leather", "#3a1e14", 0.5), origin="bottom")
        box("chairb", (0.5, 0.08, 0.6), (0, 0.92, 0.48), mat("leather", "#3a1e14", 0.5), origin="bottom")
        window_light(-3.2, 0.4, 1.9, 1.6, 1.8, 90 * D2R, 1400)
        box("cabinet", (0.6, 0.5, 1.4), (2.6, 2.6, 0), mat("cab", "#4a3a2a", 0.6), origin="bottom")
        box("frame", (0.9, 0.04, 0.6), (0.9, 3.18, 1.9), mat("frame", "#2a1f14", 0.5))
        textured_plane("pic", (0.8, 0.5), (0.9, 3.15, 1.9), paper_texture("plan", os.path.join(cache, "plan.png")),
                       rot=(90 * D2R, 0, math.pi))
        lamp(0, 0, 3.0, 60)
    elif setn == "hearing":
        room(10, 8, 4.4, "#7a7260", "#4a3426", rnd)
        wood = mat("desk", "#5a3a22", 0.5, noise=0.2)
        box("bench", (5.0, 1.0, 0.95), (0, 1.0, 0), wood, origin="bottom")
        for i in range(14):  # stacks of testimony
            x = rnd.uniform(-2.3, 2.3)
            hgt = rnd.uniform(0.08, 0.45)
            box(f"stack{i}", (0.32, 0.24, hgt), (x, rnd.uniform(0.75, 1.25), 0.95), mat("paper", "#e6dcc4", 0.9),
                origin="bottom", rot=(0, 0, rnd.uniform(-0.2, 0.2)))
        for i in range(8):
            box(f"box{i}", (0.5, 0.4, 0.35), (-4 + i * 0.55, 3.6, 0), mat("box", "#a08a6a", 0.9), origin="bottom")
            box(f"boxb{i}", (0.5, 0.4, 0.35), (-4 + i * 0.55, 3.6, 0.35), mat("box", "#a08a6a", 0.9), origin="bottom")
        box("witchair", (0.5, 0.5, 0.48), (2.6, -1.2, 0), wood, origin="bottom")
        for wx in (-3.2, 0, 3.2):
            window_light(wx, 3.95, 2.6, 1.3, 2.4, 0, 700)
        # flag: stripes on a pole
        cyl("fpole", 0.03, 2.6, (-4.2, 2.8, 0), mat("brass", "#b08a3a", 0.3, metal=0.9), origin="bottom", verts=8)
        for k in range(7):
            box(f"fs{k}", (0.9, 0.02, 0.09), (-3.7, 2.8, 2.5 - k * 0.09), mat("fr" if k % 2 == 0 else "fw",
                "#9b1c1c" if k % 2 == 0 else "#ece6d8", 0.8), origin="bottom")
        box("fcanton", (0.38, 0.025, 0.36), (-3.95, 2.79, 2.23), mat("fblue", "#1c2a5a", 0.8), origin="bottom")
        lamp(0, 0, 4.0, 90)
    elif setn == "drafting":
        room(6, 6, 3.2, "#7a745f", "#4a3426", rnd)
        box("dtable", (1.6, 1.1, 0.05), (0, 0.25, 0.78), mat("desk", "#5a3a22", 0.5), rot=(14 * D2R, 0, 0))
        plan = textured_plane("dplan", (1.3, 0.9), (0, 0.25, 0.81), paper_texture("plan", os.path.join(cache, "plan.png")),
                              rot=(14 * D2R, 0, 0))
        window_light(-3.0, 0.5, 1.9, 1.6, 1.8, 90 * D2R, 1100)
        lamp(0.6, -0.2, 1.4, 30)
        # the seal stamp comes down at ~60% of the shot
        stamp = empty("stamp", (0.35, 0.05, 1.4))
        cyl("stamph", 0.03, 0.12, (0, 0, 0.05), mat("wood", "#4a2a1a", 0.6), parent=stamp, origin="bottom", verts=10)
        cyl("stampb", 0.06, 0.04, (0, 0, 0.0), mat("brass", "#b08a3a", 0.3, metal=0.9), parent=stamp, origin="top", verts=16)
        seal = cyl("seal", 0.055, 0.002, (0.35, 0.18, 0.86), mat("sealink", "#8a1a1a", 0.6), rot=(14 * D2R, 0, 0), verts=24)

        def stamp_anim(f, stamp=stamp, seal=seal):
            u = u_of(f)
            k = smooth((u - 0.45) / 0.12) - smooth((u - 0.62) / 0.12)
            stamp.location = (0.35, 0.16, 1.35 - 0.47 * k)
            stamp.keyframe_insert("location", frame=f)
            seal.hide_render = u < 0.56
            seal.keyframe_insert("hide_render", frame=f)
        animated.append(stamp_anim)

    merge_static([c.name for c in cols])

    # ------------------------------------------------ actors
    def tank_dir(p):
        d = Vector((p.x, p.y, 0)) - TANK
        return d.normalized() if d.length > 0 else Vector((0, -1, 0))

    for ai, a in enumerate(shot.get("actors", [])):
        if "crowd" in a or "rescuers" in a or "cadets" in a:
            n = a.get("crowd") or a.get("rescuers") or a.get("cadets")
            kind = "rescuer" if "rescuers" in a else ("cadet" if "cadets" in a else "civ")
            for i in range(n):
                spec = random_spec(rnd, kind)
                if "cadets" in a:
                    p0 = Vector((a["from"][0] + rnd.uniform(-3, 3), a["from"][1] + rnd.uniform(-1.5, 1.5), 0.2))
                    p1 = Vector((a["to"][0] + rnd.uniform(-5, 5), a["to"][1] + rnd.uniform(-3, 3), 0.0))
                    people.append(dict(p=Person(f"cd{ai}_{i}", spec), mode="cadet", p0=p0, p1=p1,
                                       ph=rnd.uniform(0, 6), delay=rnd.uniform(0, 0.25)))
                    continue
                x0, x1, y0, y1 = a["area"]
                p0 = Vector((rnd.uniform(x0, x1), rnd.uniform(y0, y1), 0))
                if (p0 - TANK).length < TANK_R + 1.5:
                    continue
                if kind == "rescuer":
                    mode = rnd.choice(["wade", "gather", "carry", "stand"])
                    people.append(dict(p=Person(f"rs{ai}_{i}", spec), mode=mode, p0=p0,
                                       dirx=rnd.choice([-1, 1]), ph=rnd.uniform(0, 6), lantern=a.get("lanterns")))
                else:
                    people.append(dict(p=Person(f"cw{ai}_{i}", spec), mode=a.get("mode", "walk"), p0=p0,
                                       dirx=rnd.choice([-1, 1]), ph=rnd.uniform(0, 6), spd=rnd.uniform(1.1, 1.5)))
        elif a.get("carts"):
            for i in range(a["carts"]):
                y = rnd.choice([-3.5, 2.5])
                dirx = -1 if y > 0 else 1
                root, legs, body = horse_cart(f"cart{ai}_{i}", rnd.uniform(-40, 30), y, 90 * dirx, rnd)
                people.append(dict(cart=root, legs=legs, dirx=dirx, x0=root.location.x, y=y, ph=rnd.uniform(0, 6)))
        elif "who" in a:
            spec = CAST[a["who"]]
            p = Person(a["who"], spec)
            people.append(dict(p=p, mode=a.get("anim", "idle"), p0=Vector((a["pos"][0], a["pos"][1], a.get("z", 0))),
                               p1=Vector((a["to"][0], a["to"][1], a.get("z", 0))) if "to" in a else None,
                               face=a.get("face"), ph=rnd.uniform(0, 6)))
            if a.get("anim") == "write" and setn in ("office", "hearing"):
                p.root.location.z = 0
    lanterns = []
    for pd in people:
        if pd.get("lantern"):
            o = sphere("lantern", 0.09, (0, 0, 0), mat("lant", "#ffd08a", emit="#ffb050", es=25), parent=pd["p"].arms[1])
            o.location = (0, 0, -0.68 * pd["p"].s)
            lanterns.append(o)
    for i, lo in enumerate(lanterns[:4]):
        bpy.ops.object.light_add(type="POINT")
        pl = bpy.context.object
        pl.parent = lo
        pl.data.energy = 60
        pl.data.color = (1.0, 0.7, 0.4)
        pl.data.shadow_soft_size = 0.3

    burst_at = shot.get("burst_at", 0.0)
    flood_t = shot.get("flood_t")
    for f in range(nframes):
        sc.frame_set(f)
        t = f / FPS
        u = u_of(f)
        for fn in animated:
            fn(f)
        for pd in people:
            if "cart" in pd:
                root = pd["cart"]
                spd = 1.6
                if shot.get("state") in ("flood", "burst"):
                    spd = 3.5 if u > burst_at else 1.6
                root.location.x = pd["x0"] + pd["dirx"] * spd * t
                root.keyframe_insert("location", frame=f)
                for k, lg in enumerate(pd["legs"]):
                    lg.rotation_euler = (math.sin(t * 2 * math.pi * 1.1 * spd / 1.6 + k * 1.6 + pd["ph"]) * 0.45, 0, 0)
                    lg.keyframe_insert("rotation_euler", frame=f)
                continue
            p, mode = pd["p"], pd["mode"]
            if mode == "cadet":
                k = smooth((u - pd["delay"]) / 0.9)
                loc = pd["p0"].lerp(pd["p1"], k)
                d = pd["p1"] - pd["p0"]
                p.key(f, loc, face_toward(d), "run" if 0 < k < 1 else "stand", t, pd["ph"])
            elif mode == "walk" and pd.get("p1") is not None:  # named character walking to a mark
                k = smooth(u / 0.95)
                d = pd["p1"] - pd["p0"]
                p.key(f, pd["p0"].lerp(pd["p1"], k), face_toward(d), "walk" if k < 1 else "stand", t, pd["ph"])
            elif mode in ("walk",):
                loc = pd["p0"] + Vector((pd["dirx"] * pd["spd"] * t, 0, 0))
                p.key(f, loc, 90 * pd["dirx"], "walk", t, pd["ph"])
            elif mode == "flee":
                start = burst_at if shot.get("state") == "burst" else 0.0
                if u < start:
                    loc = pd["p0"] + Vector((pd["dirx"] * pd["spd"] * t, 0, 0))
                    pd["pf"] = loc.copy()
                    pd["tf"] = t
                    p.key(f, loc, 90 * pd["dirx"], "walk", t, pd["ph"])
                else:
                    base = pd.get("pf", pd["p0"])
                    tt = t - pd.get("tf", 0.0)
                    d = tank_dir(base)
                    d = Vector((d.x * 0.6 + pd["dirx"] * 0.8, min(d.y, -0.1) * 0.8, 0)).normalized()
                    loc = base + d * min(tt * 0.4, 1.0) * 4.6 * tt
                    loc.y = max(loc.y, -8.4)
                    p.key(f, loc, face_toward(d), "flee", t, pd["ph"], look=25 * math.sin(t * 2))
            elif mode in ("wade", "carry"):
                loc = pd["p0"] + Vector((pd["dirx"] * 0.45 * t, 0, -0.25))
                p.key(f, loc, 90 * pd["dirx"], mode, t, pd["ph"])
            elif mode in ("gather", "stand"):
                loc = pd["p0"] + Vector((0, 0, -0.25 if shot.get("state") in ("after",) else 0))
                p.key(f, loc, pd.get("face") or (pd["ph"] * 57) % 360, mode, t, pd["ph"])
            else:
                if pd.get("p1") is not None:
                    k = smooth(u * 1.1)
                    loc = pd["p0"].lerp(pd["p1"], k)
                    face = face_toward(pd["p1"] - pd["p0"])
                    act = mode if k < 1 else "idle"
                else:
                    loc = pd["p0"]
                    face = pd.get("face") or 0
                    act = mode
                p.key(f, loc, face, act, t, pd["ph"])

    # ------------------------------------------------ camera
    cam_cfg = shot["cam"]
    cd = bpy.data.cameras.new("cam")
    cd.lens = cam_cfg.get("lens", 35)
    cd.sensor_width = 36
    cam = link(bpy.data.objects.new("cam", cd))
    sc.camera = cam
    cd.clip_end = 1000
    tgt = empty("cam_target")
    con = cam.constraints.new("TRACK_TO")
    con.target = tgt
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    if cam_cfg.get("lens", 35) >= 32 or setn != "waterfront":
        cd.dof.use_dof = True
        cd.dof.focus_object = tgt
        cd.dof.aperture_fstop = 2.8 if setn != "waterfront" else 5.6
    shake = cam_cfg.get("shake", 0.0)
    ph = [rnd.uniform(0, 6.28) for _ in range(6)]
    for f in range(nframes):
        u = smooth(u_of(f))
        t = f / FPS
        jit = Vector((0.0, 0.0, 0.0))
        hand = 0.02 + 0.0
        jit += Vector((hand * math.sin(0.9 * t + ph[0]), hand * math.sin(1.1 * t + ph[1]), hand * math.sin(0.7 * t + ph[2])))
        if shake:
            k = shake * (smooth((u_of(f) - burst_at) / 0.05) if shot.get("state") == "burst" else 1.0)
            jit += k * Vector((0.12 * math.sin(23 * t + ph[3]), 0.1 * math.sin(19 * t + ph[4]), 0.12 * math.sin(29 * t + ph[5])))
        cam.location = Vector(cam_cfg["from"]).lerp(Vector(cam_cfg["to"]), u) + jit
        cam.keyframe_insert("location", frame=f)
        tgt.location = Vector(cam_cfg["look_from"]).lerp(Vector(cam_cfg["look_to"]), u) + jit * 0.3
        tgt.keyframe_insert("location", frame=f)
    if setn == "waterfront":  # soft camera fill so faces and the foreground read in winter light
        bpy.ops.object.light_add(type="POINT")
        fl = bpy.context.object
        fl.parent = cam
        fl.data.energy = {"night": 800, "dusk": 500}.get(time, 150)
        fl.data.use_shadow = False
        fl.data.shadow_soft_size = 2.0

    # ------------------------------------------------ render settings
    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = (1920, 1080) if not still else (960, 540)
    r.resolution_percentage = 100
    e = sc.eevee
    for k_, v in dict(taa_render_samples=samples if not still else 8, use_raytracing=False, shadow_ray_count=1,
                      shadow_step_count=2, use_shadows=True, shadow_resolution_scale=0.5).items():
        try:
            setattr(e, k_, v)
        except Exception:
            pass
    try:
        sc.view_settings.view_transform = "AgX"
        sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass
    sc.view_settings.exposure = {"night": 1.4, "dusk": 0.9, "sunset": 0.3, "dawn": 0.4}.get(time, 0.0) \
        + (0.6 if setn != "waterfront" else 0.0) + shot.get("exposure", 0.0)
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.compression = 15
    os.makedirs(out_dir, exist_ok=True)
    if still:
        for frac in (0.1, 0.5, 0.9):
            f = int(frac * (nframes - 1))
            sc.frame_set(f)
            r.filepath = os.path.join(out_dir, f"still_{int(frac * 100):02d}.png")
            bpy.ops.render.render(write_still=True)
        return
    for f in range(nframes):  # a killed render can leave a truncated frame: redo it
        fp = os.path.join(out_dir, f"f_{f:04d}.png")
        if os.path.exists(fp) and os.path.getsize(fp) < 1000:
            os.remove(fp)
    if flood is not None:
        sc.frame_set(0)
    todo = [f for f in range(nframes) if not os.path.exists(os.path.join(out_dir, f"f_{f:04d}.png"))]
    if not todo:
        return
    sc.frame_start = todo[0]
    r.filepath = os.path.join(out_dir, "f_####")
    r.use_overwrite = False
    r.use_placeholder = False
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    doc = json.load(open(a[0]))
    shot = next(s for s in doc["shots"] if s["id"] == a[1])
    samples = int(a[a.index("--samples") + 1]) if "--samples" in a else 2
    build(doc, shot, a[2], int(a[3]), still="--still" in a, samples=samples)
    print("DONE", a[1])
