"""Build and render ONE shot of a story3d.json in Blender (bpy module).

usage: python3 engine3d/build.py story3d.json SHOT_INDEX OUT_DIR NUM_FRAMES [--still] [--res 720]

Writes OUT_DIR/f_####.png and OUT_DIR/track.json (2D screen positions of heads / coins, for
counters drawn in post). All geometry, characters and materials are generated here: original,
commercially usable, no third-party assets.
"""
import json
import math
import os
import random
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Euler, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import faces  # noqa: E402

FPS = 30
D2R = math.pi / 180


# ------------------------------------------------------------------ helpers

def hexrgb(h, a=1.0):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
    return (*lin, a)


_MATS = {}


def mat(name, color, rough=0.55, metal=0.0, emit=None, emit_strength=0.0, spec=0.4):
    key = (name, color, rough, metal, emit, emit_strength)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = hexrgb(color) if isinstance(color, str) else color
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    for k in ("Specular IOR Level", "Specular"):
        if k in bsdf.inputs:
            bsdf.inputs[k].default_value = spec
            break
    if emit:
        for k in ("Emission Color", "Emission"):
            if k in bsdf.inputs:
                bsdf.inputs[k].default_value = hexrgb(emit)
                break
        bsdf.inputs["Emission Strength"].default_value = emit_strength
    _MATS[key] = m
    return m


def noisy_mat(name, c1, c2, scale=8.0, rough=0.85):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = hexrgb(c1)
    ramp.color_ramp.elements[1].color = hexrgb(c2)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = rough
    return m


def box(name, size, loc, material, bevel=0.05, parent=None, origin="center", rot=(0, 0, 0), segs=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
    o = bpy.context.object
    o.name = name
    sx, sy, sz = size
    for v in o.data.vertices:
        v.co.x *= sx
        v.co.y *= sy
        v.co.z *= sz
        if origin == "top":
            v.co.z -= sz / 2
        elif origin == "bottom":
            v.co.z += sz / 2
    o.data.materials.append(material)
    if bevel > 0:
        md = o.modifiers.new("bev", "BEVEL")
        md.width = bevel
        md.segments = segs
        md.limit_method = "NONE"
        try:
            md.harden_normals = True
        except Exception:
            pass
        for p in o.data.polygons:
            p.use_smooth = True
    if parent:
        o.parent = parent
    o.location = loc
    o.rotation_euler = rot
    return o


def cyl(name, r, depth, loc, material, rot=(0, 0, 0), verts=24, parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, vertices=verts, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(material)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        o.parent = parent
        o.location = loc
    return o


def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(o)
    if parent:
        o.parent = parent
    o.location = loc
    return o


def prism_roof(name, w, d, h, loc, material):
    me = bpy.data.meshes.new(name)
    hw, hd = w / 2, d / 2
    vs = [(-hw, -hd, 0), (hw, -hd, 0), (hw, hd, 0), (-hw, hd, 0), (-hw, 0, h), (hw, 0, h)]
    fs = [(0, 1, 5, 4), (3, 4, 5, 2), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]
    me.from_pydata(vs, [], fs)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(material)
    o.location = loc
    md = o.modifiers.new("sol", "SOLIDIFY")
    md.thickness = 0.25
    return o


# ------------------------------------------------------------------ world & lights

SKIES = {
    "day":    ("#2f8ff0", "#bfe4ff", 1.0),
    "sunset": ("#3d4f9a", "#ff9a5c", 0.9),
    "dawn":   ("#6f8fd6", "#ffc8a0", 0.9),
    "night":  ("#0e1a4a", "#2b3f7a", 0.7),
}


def setup_world(time):
    sc = bpy.context.scene
    w = bpy.data.worlds.new("sky")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes.get("Background")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    top, hor, strength = SKIES[time]
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = hexrgb(hor)
    ramp.color_ramp.elements[1].position = 0.45
    ramp.color_ramp.elements[1].color = hexrgb(top)
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    # Generated z for world goes 0..1 bottom->top roughly; remap
    mapr = nt.nodes.new("ShaderNodeMapRange")
    mapr.inputs["From Min"].default_value = 0.0
    mapr.inputs["From Max"].default_value = 0.55
    nt.links.new(sep.outputs["Z"], mapr.inputs["Value"])
    nt.links.new(mapr.outputs["Result"], ramp.inputs["Fac"])
    col = ramp.outputs["Color"]
    if time == "night":
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 400
        st = nt.nodes.new("ShaderNodeValToRGB")
        st.color_ramp.elements[0].position = 0.72
        st.color_ramp.elements[0].color = (0, 0, 0, 1)
        st.color_ramp.elements[1].position = 0.76
        st.color_ramp.elements[1].color = (1.5, 1.5, 1.3, 1)
        nt.links.new(tc.outputs["Generated"], noise.inputs["Vector"])
        nt.links.new(noise.outputs["Fac"], st.inputs["Fac"])
        add = nt.nodes.new("ShaderNodeMixRGB")
        add.blend_type = "ADD"
        add.inputs["Fac"].default_value = 1.0
        nt.links.new(col, add.inputs[1])
        nt.links.new(st.outputs["Color"], add.inputs[2])
        col = add.outputs["Color"]
    nt.links.new(col, bg.inputs["Color"])
    bg.inputs["Strength"].default_value = strength


def sun(time):
    cfg = {
        "day":    ("#fff1d6", 5.5, 42, 35),
        "sunset": ("#ff9b5c", 4.5, 12, 60),
        "dawn":   ("#ffc9a8", 4.0, 18, -50),
        "night":  ("#9fb4ff", 1.1, 45, 20),
    }[time]
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 20))
    s = bpy.context.object
    s.data.color = hexrgb(cfg[0])[:3]
    s.data.energy = cfg[1]
    s.data.angle = 1.2 * D2R
    s.rotation_euler = Euler(((90 - cfg[2]) * D2R, 0, cfg[3] * D2R), "XYZ")
    # soft fill from the opposite side so shadows are never pitch black
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 20))
    f = bpy.context.object
    f.data.energy = cfg[1] * 0.10
    f.data.color = hexrgb("#bcd4ff")[:3]
    f.data.use_shadow = False
    f.rotation_euler = Euler((60 * D2R, 0, (cfg[3] + 180) * D2R), "XYZ")


def thriller_world(sc, shot, time):
    """Suspense look: dimmer sky, low-lying fog that catches light beams, cold moon rim light."""
    nt = sc.world.node_tree
    bg = nt.nodes.get("Background")
    bg.inputs["Strength"].default_value *= 0.55 if time == "night" else 0.8
    for n in nt.nodes:  # no speckled stars: under fog they read as noise, a clean gradient reads as night
        if n.bl_idname == "ShaderNodeMixRGB" and n.blend_type == "ADD":
            n.inputs["Fac"].default_value = 0.0
    indoor = shot["set"] in ("interior", "classroom")
    fog = shot.get("fog", 0.012 if indoor else 0.010 if time == "night" else 0.006)
    if fog > 0:
        vol = nt.nodes.new("ShaderNodeVolumeScatter")
        vol.inputs["Density"].default_value = fog
        vol.inputs["Anisotropy"].default_value = 0.45
        vol.inputs["Color"].default_value = (0.75, 0.82, 1.0, 1)
        out = nt.nodes.get("World Output")
        nt.links.new(vol.outputs[0], out.inputs["Volume"])
        e = sc.eevee
        for k, v in (("volumetric_end", 45.0), ("volumetric_tile_size", "8"), ("volumetric_samples", 64), ("volumetric_shadow_samples", 16),
                     ("volumetric_light_clamp", 0.0)):
            try:
                setattr(e, k, v)
            except Exception:
                pass
    if shot["set"] not in ("interior", "classroom"):
        # cold back light from high behind the scene: silhouettes and rim on the actors
        bpy.ops.object.light_add(type="SUN", location=(0, 0, 20))
        rim = bpy.context.object
        rim.data.color = hexrgb("#8fb0ff")[:3]
        rim.data.energy = 2.2 if time == "night" else 1.2
        rim.data.angle = 2 * D2R
        rim.rotation_euler = Euler((-55 * D2R, 0, 15 * D2R), "XYZ")
    else:
        # a single warm practical (lamp) instead of flat room light
        point_light((3.5, 2.5, 4.2), "#ffb26b", shot.get("lamp", 250 if time == "night" else 600), 0.4)
        if time == "night":  # the room's own lamp and bounce were sized for daytime: dim them
            for o in bpy.context.scene.objects:
                if o.type == "LIGHT" and o.data.type == "POINT" and o.data.energy == 120:
                    o.data.energy = 25


def flashlight(c, energy=1400):
    """Torch in the right hand: a small body, a glowing lens and a spot light shining down the arm."""
    body = box(c.id + "_torch", (0.16, 0.16, 0.5), (0, 0, -1.2), mat("torch", "#2b2d42", 0.4, 0.6), 0.04, c.armR)
    lens = box(c.id + "_lens", (0.2, 0.2, 0.04), (0, 0, -1.46), mat("lens", "#fff4d6", 0.2, emit="#fff1c9",
                                                                     emit_strength=12.0), 0.02, c.armR)
    bpy.ops.object.light_add(type="SPOT", location=(0, 0, 0))
    sp = bpy.context.object
    sp.data.energy = energy
    sp.data.color = hexrgb("#fff0d2")[:3]
    sp.data.spot_size = 34 * D2R
    sp.data.spot_blend = 0.35
    sp.data.shadow_soft_size = 0.05
    sp.parent = c.armR
    sp.location = (0, 0, -1.5)
    return body, lens, sp


def point_light(loc, color, energy, radius=0.3):
    bpy.ops.object.light_add(type="POINT", location=loc)
    l = bpy.context.object
    l.data.color = hexrgb(color)[:3]
    l.data.energy = energy
    l.data.shadow_soft_size = radius
    return l


# ------------------------------------------------------------------ sets

HOUSE_COLORS = ["#e07a5f", "#f2cc8f", "#81b29a", "#a8dadc", "#f4a261", "#cdb4db", "#ffd6a5", "#bde0fe"]


def house(x, y_front, w, d, h, color, night, rnd, door_color="#6d4c41"):
    wall = mat("wall" + color, color, 0.8)
    trim = mat("trim", "#fdfcf7", 0.6)
    box("house", (w, d, h), (x, y_front + d / 2, 0), wall, bevel=0.04, origin="bottom")
    roofc = rnd.choice(["#8d3b2f", "#5c4b51", "#3d5a80", "#6b4f3a"])
    prism_roof("roof", w + 0.8, d + 0.8, h * 0.55, (x, y_front + d / 2, h), mat("roof" + roofc, roofc, 0.7))
    # door
    box("door", (1.3, 0.15, 2.3), (x, y_front - 0.05, 0), mat("door" + door_color, door_color, 0.5),
        bevel=0.03, origin="bottom")
    box("doorframe", (1.6, 0.1, 2.55), (x, y_front - 0.01, 0), trim, bevel=0.02, origin="bottom")
    cyl("knob", 0.07, 0.1, (x + 0.45, y_front - 0.16, 1.1), mat("gold", "#d4a017", 0.25, 1.0), rot=(90 * D2R, 0, 0))
    # step
    box("step", (2.0, 0.8, 0.18), (x, y_front - 0.4, 0), mat("step", "#b8b8b8", 0.9), bevel=0.02, origin="bottom")
    # windows
    lit = night and rnd.random() < 0.85
    glass = mat("glasslit" if lit else "glass", "#ffd27a" if lit else "#9ecfff", 0.1,
                emit="#ffc35a" if lit else None, emit_strength=3.0 if lit else 0.0)
    for wx in (-w * 0.3, w * 0.3):
        for wz in ((1.4,) if h < 5 else (1.4, 3.6)):
            box("winframe", (1.5, 0.12, 1.4), (x + wx, y_front - 0.02, wz), trim, bevel=0.02, origin="bottom")
            box("win", (1.25, 0.14, 1.15), (x + wx, y_front - 0.04, wz + 0.12), glass, bevel=0.0, origin="bottom")
            box("sill", (1.7, 0.3, 0.12), (x + wx, y_front - 0.15, wz - 0.06), trim, bevel=0.02, origin="bottom")
    # chimney
    box("chimney", (0.7, 0.7, 2.0), (x + w * 0.28, y_front + d * 0.7, h + 0.6), mat("brick", "#9c4a3a", 0.9),
        bevel=0.03, origin="bottom")
    # bushes
    bush = mat("bush", "#4f8a3c", 0.9)
    for bx in (-w * 0.33, w * 0.33):
        box("bush", (1.6, 0.9, 0.9), (x + bx, y_front - 0.7, 0), bush, bevel=0.25, origin="bottom", segs=4)
    if lit:
        point_light((x, y_front - 1.2, 2.6), "#ffc35a", 60, 0.2)


def tree(x, y, s, rnd):
    trunk = mat("trunk", "#6b4a2f", 0.9)
    leaf = mat("leaf" + str(rnd.randint(0, 2)), rnd.choice(["#3f7d3a", "#4f9a44", "#5aa04a"]), 0.8)
    box("trunk", (0.5 * s, 0.5 * s, 2.4 * s), (x, y, 0), trunk, bevel=0.05, origin="bottom")
    box("leaves1", (2.8 * s, 2.8 * s, 1.8 * s), (x, y, 2.1 * s), leaf, bevel=0.3, origin="bottom", segs=4)
    box("leaves2", (2.0 * s, 2.0 * s, 1.3 * s), (x + 0.1, y - 0.1, 3.6 * s), leaf, bevel=0.3, origin="bottom", segs=4)


def lamppost(x, y, night):
    metal = mat("lampmetal", "#2f3640", 0.4, 0.6)
    cyl("pole", 0.09, 4.2, (x, y, 2.1), metal, verts=12)
    bulb = mat("bulb", "#fff1c1", 0.2, emit="#ffd98a", emit_strength=8.0 if night else 0.5)
    box("lamp", (0.5, 0.5, 0.5), (x, y, 4.2), bulb, bevel=0.08)
    box("lampcap", (0.7, 0.7, 0.15), (x, y, 4.5), metal, bevel=0.03)
    if night:
        point_light((x, y, 3.9), "#ffcf7a", 450, 0.25)


def build_street(time, rnd):
    night = time == "night"
    ground = noisy_mat("grass", "#4c8f3a", "#6db352", 3.0)
    box("ground", (200, 200, 0.2), (0, 40, -0.1), ground, bevel=0)
    box("road", (200, 8.5, 0.06), (0, -5.0, 0.0), noisy_mat("asphalt", "#3a3d44", "#4a4e57", 40, 0.9),
        bevel=0, origin="bottom")
    dash = mat("dash", "#f1c40f", 0.6)
    for i in range(-14, 15):
        box("dash", (1.8, 0.22, 0.02), (i * 4.0, -5.0, 0.06), dash, bevel=0, origin="bottom")
    box("curb", (200, 0.35, 0.22), (0, -0.75, 0), mat("curb", "#c9c9c9", 0.8), bevel=0.03, origin="bottom")
    sw = noisy_mat("sidewalk", "#cfcac2", "#bdb7ad", 20, 0.85)
    box("sidewalk", (200, 2.2, 0.14), (0, 0.5, 0), sw, bevel=0, origin="bottom")
    for i in range(-50, 51):
        box("swline", (0.04, 2.2, 0.01), (i * 1.6, 0.5, 0.14), mat("swl", "#a9a39a", 0.9), bevel=0, origin="bottom")
    # garden paths to every door
    path = mat("path", "#d6cbb8", 0.9)
    xs = [-27, -18, -9, 0, 9, 18, 27]
    for i, x in enumerate(xs):
        c = HOUSE_COLORS[(i * 3 + 1) % len(HOUSE_COLORS)] if x != 0 else "#a8dadc"
        house(x, 8.2, 7.2, 6.5, 4.6 if i % 2 else 6.0, c, night, rnd,
              door_color="#c0392b" if x == 0 else rnd.choice(["#6d4c41", "#2d6a4f", "#1d3557"]))
        box("path", (1.6, 6.6, 0.03), (x, 4.6, 0.0), path, bevel=0, origin="bottom")
        # picket fence with a gap at the path
        picket = mat("picket", "#fafafa", 0.6)
        for px in [x - 4.3 + k * 0.45 for k in range(20)]:
            if abs(px - x) < 1.1:
                continue
            box("picket", (0.16, 0.08, 1.0), (px, 1.8, 0), picket, bevel=0.02, origin="bottom", segs=2)
        box("rail", (3.3, 0.06, 0.1), (x - 2.55, 1.8, 0.6), picket, bevel=0.01, origin="bottom")
        box("rail", (3.3, 0.06, 0.1), (x + 2.55, 1.8, 0.6), picket, bevel=0.01, origin="bottom")
    for x in (-22.5, -13.5, -4.5, 4.5, 13.5, 22.5):
        tree(x, 6.0, rnd.uniform(0.9, 1.2), rnd)
    for x in (-12, 12, -30, 30):
        lamppost(x, -0.3, night)
    # distant hills and trees for depth
    hill = mat("hill", "#6f9e5b" if not night else "#24402a", 0.95)
    for i, x in enumerate(range(-60, 61, 24)):
        box("hill", (30, 10, 6 + (i % 3) * 3), (x, 45, 0), hill, bevel=2.5, origin="bottom", segs=4)
    for k in range(30):
        tree(rnd.uniform(-50, 50), rnd.uniform(22, 36), rnd.uniform(1.2, 1.8), rnd)
    # mailbox for Mia's house
    box("mailpost", (0.15, 0.15, 1.1), (1.6, 1.4, 0), mat("wood", "#7a5230", 0.8), bevel=0.02, origin="bottom")
    box("mailbox", (0.45, 0.8, 0.45), (1.6, 1.4, 1.1), mat("mailred", "#c0392b", 0.4), bevel=0.12, origin="bottom")


def build_interior(time, rnd):
    floor = noisy_mat("wood", "#a5714a", "#8a5a38", 6, 0.6)
    box("floor", (16, 12, 0.2), (0, 1, -0.1), floor, bevel=0)
    for i in range(-8, 9):
        box("plank", (0.03, 12, 0.01), (i * 1.0, 1, 0.0), mat("plankline", "#6e4628", 0.8), bevel=0, origin="bottom")
    wallm = mat("iwall", "#f2e3c6", 0.9)
    box("backwall", (16, 0.3, 12), (0, 5.5, 0), wallm, bevel=0, origin="bottom")
    box("lwall", (0.3, 12, 12), (-7.5, 1, 0), wallm, bevel=0, origin="bottom")
    box("rwall", (0.3, 12, 12), (7.5, 1, 0), wallm, bevel=0, origin="bottom")
    box("skirting", (16, 0.35, 0.35), (0, 5.3, 0), mat("skirt", "#fdfcf7", 0.6), bevel=0.02, origin="bottom")
    # window with daylight
    box("iwinframe", (3.4, 0.4, 2.6), (-3.2, 5.35, 2.0), mat("frame", "#fdfcf7", 0.5), bevel=0.04, origin="bottom")
    night = time == "night"
    box("iwin", (3.0, 0.45, 2.2), (-3.2, 5.3, 2.2), mat("iglass" + time, "#1b2a4a" if night else "#cfe8ff", 0.1,
                                                         emit="#3a5a9a" if night else "#e9f4ff",
                                                         emit_strength=0.8 if night else 2.5), bevel=0, origin="bottom")
    for k in range(2):  # window bars
        box("iwbar", (0.08, 0.5, 2.2) if k == 0 else (3.0, 0.5, 0.08), (-3.2, 5.27, 2.2 if k == 0 else 3.3),
            mat("frame", "#fdfcf7", 0.5), bevel=0.0, origin="bottom")
    bpy.ops.object.light_add(type="AREA", location=(-3.2, 4.6, 3.2))
    a = bpy.context.object
    a.data.size = 3.0
    a.data.energy = 160 if night else 450
    a.data.color = hexrgb("#9db8ff" if night else "#fff1dd")[:3]
    a.rotation_euler = Euler((-75 * D2R, 0, 0), "XYZ")
    # couch
    cm = mat("couch", "#4a5899", 0.85)
    box("couchbase", (4.2, 1.6, 0.9), (3.0, 4.2, 0), cm, bevel=0.15, origin="bottom")
    box("couchback", (4.2, 0.5, 1.1), (3.0, 4.85, 0.8), cm, bevel=0.18, origin="bottom")
    box("couchl", (0.5, 1.6, 1.3), (0.9, 4.2, 0), cm, bevel=0.18, origin="bottom")
    box("couchr", (0.5, 1.6, 1.3), (5.1, 4.2, 0), cm, bevel=0.18, origin="bottom")
    box("pillow", (0.9, 0.3, 0.7), (2.0, 4.5, 0.9), mat("pillow", "#f4a261", 0.9), bevel=0.15, origin="bottom",
        rot=(0, 0, 0.15))
    # table, rug, lamp, pictures, door
    box("rug", (6, 4, 0.03), (0.5, 2.2, 0.0), noisy_mat("rug", "#b23a48", "#8c2f39", 12, 0.95), bevel=0,
        origin="bottom")
    tm = mat("table", "#6b4226", 0.5)
    box("tabletop", (2.4, 1.2, 0.12), (1.2, 2.6, 0.6), tm, bevel=0.03, origin="bottom")
    for dx in (-1.05, 1.05):
        for dy in (-0.45, 0.45):
            box("tleg", (0.1, 0.1, 0.6), (1.2 + dx, 2.6 + dy, 0), tm, bevel=0.01, origin="bottom")
    box("mug", (0.25, 0.25, 0.3), (1.5, 2.6, 0.72), mat("mug", "#f1faee", 0.4), bevel=0.05, origin="bottom")
    lm = mat("lampbase", "#2f3640", 0.4, 0.5)
    cyl("lpole", 0.05, 2.2, (6.3, 4.6, 1.1), lm, verts=12)
    box("shade", (0.9, 0.9, 0.7), (6.3, 4.6, 2.2), mat("shade", "#ffe8b0", 0.8, emit="#ffd37a",
                                                         emit_strength=2.0), bevel=0.1, origin="bottom")
    point_light((6.3, 4.4, 2.4), "#ffcf7a", 120, 0.3)
    for (x, z, c) in ((1.0, 3.6, "#81b29a"), (3.6, 3.8, "#e07a5f"), (5.6, 3.5, "#3d5a80")):
        box("pframe", (1.3, 0.1, 1.0), (x, 5.3, z), mat("pframe", "#5a3e2b", 0.5), bevel=0.03, origin="bottom")
        box("pic", (1.1, 0.12, 0.8), (x, 5.28, z + 0.1), mat("pic" + c, c, 0.7), bevel=0, origin="bottom")
    box("idoor", (0.2, 1.6, 3.0), (-7.3, -1.5, 0), mat("idoor", "#7b4b2a", 0.5), bevel=0.04, origin="bottom")
    # notice on the wall
    box("notice", (1.0, 0.06, 1.3), (-0.6, 5.32, 2.8), mat("paper", "#fffaf0", 0.9), bevel=0.01, origin="bottom",
        rot=(0, 0.05, 0))
    # warm ambient bounce
    bpy.ops.object.light_add(type="AREA", location=(0, -2, 6.5))
    b = bpy.context.object
    b.data.size = 10
    b.data.energy = 50 if night else 220
    b.data.color = hexrgb("#8fa6d8" if night else "#ffe4c4")[:3]


def build_props(props):
    for p in props or []:
        x, y = p["pos"]
        if p["type"] == "bike":
            dark = mat("tire", "#1e1e1e", 0.8)
            frame = mat("bikeframe", "#e63946", 0.35, 0.3)
            for dx in (-0.8, 0.8):
                bpy.ops.mesh.primitive_torus_add(major_radius=0.55, minor_radius=0.07, location=(x + dx, y, 0.6),
                                                 rotation=(90 * D2R, 0, 0))
                bpy.context.object.data.materials.append(dark)
            box("bf1", (1.6, 0.08, 0.08), (x, y, 0.95), frame, bevel=0.02, rot=(0, -0.25, 0))
            box("bf2", (0.08, 0.08, 0.8), (x - 0.2, y, 0.85), frame, bevel=0.02, rot=(0, 0.3, 0))
            box("seat", (0.4, 0.18, 0.08), (x - 0.35, y, 1.3), dark, bevel=0.03)
            box("bars", (0.08, 0.7, 0.06), (x + 0.65, y, 1.35), dark, bevel=0.02)
        elif p["type"] == "bowl":  # soup bowl on the interior table (top at z 0.72)
            z = p.get("z", 0.72)
            cyl("bowl", 0.26, 0.16, (x, y, z + 0.08), mat("bowl", "#f1faee", 0.35))
            cyl("soup", 0.22, 0.02, (x, y, z + 0.15), mat("soup", "#e9a03b", 0.4))
        elif p["type"] == "box":
            box("parcel", (0.8, 0.6, 0.55), (x, y, 0), mat("cardboard", "#c89f6a", 0.9), bevel=0.03,
                origin="bottom")
            box("tape", (0.82, 0.12, 0.56), (x, y, 0), mat("tape", "#e8d4a8", 0.6), bevel=0.0, origin="bottom")


# ------------------------------------------------------------------ characters

FACE_IMGS = {}


def face_material(expr, face_dir):
    if expr in FACE_IMGS:
        return FACE_IMGS[expr]
    m = bpy.data.materials.new("face_" + expr)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(face_dir, f"face_{expr}.png"))
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    bsdf.inputs["Roughness"].default_value = 0.6
    try:
        m.surface_render_method = "DITHERED"
    except Exception:
        m.blend_method = "HASHED"
    FACE_IMGS[expr] = m
    return m


class Char:
    def __init__(self, cid, look, face_dir):
        self.id = cid
        s = look.get("scale", 1.0)
        skin = mat("skin" + look["skin"], look["skin"], 0.5)
        shirt = mat("shirt" + look["shirt"], look["shirt"], 0.7)
        pants = mat("pants" + look["pants"], look["pants"], 0.75)
        hairm = mat("hair" + look["hair"], look["hair"], 0.6)
        self.root = empty(cid + "_root")
        self.root.scale = (s, s, s)
        self.hips = empty(cid + "_hips", (0, 0, 1.0), self.root)
        self.legL = box(cid + "_legL", (0.48, 0.5, 1.0), (0.26, 0, 0), pants, 0.06, self.hips, "top")
        self.legR = box(cid + "_legR", (0.48, 0.5, 1.0), (-0.26, 0, 0), pants, 0.06, self.hips, "top")
        for leg in (self.legL, self.legR):  # shoes
            box(cid + "_shoe", (0.52, 0.62, 0.18), (0, -0.05, -0.92), mat("shoe", "#2b2b2b", 0.5), 0.05, leg, "center")
        self.torso = empty(cid + "_torso", (0, 0, 0), self.hips)
        box(cid + "_body", (1.05, 0.55, 1.05), (0, 0, 0.525), shirt, 0.08, self.torso)
        self.armL = box(cid + "_armL", (0.42, 0.45, 1.0), (0.76, 0, 1.0), shirt, 0.07, self.torso, "top")
        self.armR = box(cid + "_armR", (0.42, 0.45, 1.0), (-0.76, 0, 1.0), shirt, 0.07, self.torso, "top")
        for arm in (self.armL, self.armR):  # hands
            box(cid + "_hand", (0.4, 0.43, 0.25), (0, 0, -0.95), skin, 0.08, arm)
        self.neck = empty(cid + "_neck", (0, 0, 1.06), self.torso)
        self.head = box(cid + "_head", (0.95, 0.85, 0.85), (0, 0, 0.44), skin, 0.2, self.neck, segs=4)
        # hair
        style = look.get("hair_style", "short")
        box(cid + "_hairtop", (1.0, 0.92, 0.24), (0, 0.02, 0.4), hairm, 0.1, self.head)
        box(cid + "_hairback", (1.0, 0.25, 0.75 if style != "long" else 1.15),
            (0, 0.36, 0.05 if style != "long" else -0.12), hairm, 0.1, self.head)
        if style == "long":
            for sx in (-0.47, 0.47):
                box(cid + "_hairside", (0.12, 0.75, 1.05), (sx, 0.1, -0.08), hairm, 0.05, self.head)
        if style == "bun":
            box(cid + "_bun", (0.45, 0.45, 0.4), (0, 0.25, 0.65), hairm, 0.18, self.head, segs=4)
        hat = look.get("hat")
        if hat:
            hm = mat("hat" + look.get("hat_color", "#222"), look.get("hat_color", "#222222"), 0.5)
            if hat == "cap":
                box(cid + "_cap", (1.04, 0.96, 0.3), (0, 0.02, 0.52), hm, 0.1, self.head)
                box(cid + "_brim", (0.9, 0.55, 0.07), (0, -0.62, 0.42), hm, 0.03, self.head)
            elif hat == "crown":
                gold = mat("crowngold", look.get("hat_color", "#ffc300"), 0.25, 0.9)
                box(cid + "_crband", (0.9, 0.84, 0.18), (0, 0, 0.57), gold, 0.02, self.head)
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        box(cid + "_crpt%d%d" % (sx + 1, sy + 1), (0.16, 0.16, 0.22),
                            (sx * 0.37, sy * 0.34, 0.75), gold, 0.03, self.head)
                box(cid + "_crgem", (0.14, 0.05, 0.12), (0, -0.43, 0.57), mat("gem", "#e63946", 0.2), 0.02,
                    self.head)
            elif hat == "tophat":
                box(cid + "_tbrim", (1.4, 1.3, 0.08), (0, 0, 0.5), hm, 0.03, self.head)
                box(cid + "_ttop", (0.85, 0.8, 0.8), (0, 0, 0.92), hm, 0.05, self.head)
                box(cid + "_tband", (0.87, 0.82, 0.14), (0, 0, 0.62), mat("band", "#c9a227", 0.3, 0.8), 0.02,
                    self.head)
        # faces: one plane per expression, toggled with keyframed visibility
        self.faces = {}
        for e in faces.EXPRS:
            bpy.ops.mesh.primitive_plane_add(size=1)
            p = bpy.context.object
            p.name = f"{cid}_face_{e}"
            p.scale = (0.82, 0.72, 1)
            p.rotation_euler = (90 * D2R, 0, 0)
            p.parent = self.head
            p.location = (0, -0.432, -0.04)
            p.data.materials.append(face_material(e, face_dir))
            self.faces[e] = p
        self.cur_face = None
        self.scale = s

    def head_world(self):
        return self.head.matrix_world @ Vector((0, 0, 0.75 + (0.55 if self.has_tall_hat() else
                                                          0.35 if self.has_bun() else
                                                          0.3 if self.has_crown() else 0)))

    def has_crown(self):
        return any(o.name.endswith("_crband") for o in self.head.children)

    def has_bun(self):
        return any(o.name.endswith("_bun") for o in self.head.children)

    def has_tall_hat(self):
        return any(o.name.endswith("_ttop") for o in self.head.children)

    def set_face(self, expr, f):
        if expr == self.cur_face:
            return
        for e, p in self.faces.items():
            vis = e == expr
            p.hide_render = not vis
            p.hide_viewport = not vis
            p.keyframe_insert("hide_render", frame=f)
            p.keyframe_insert("hide_viewport", frame=f)
        self.cur_face = expr


def voice_envelope(out_dir, idx, nframes):
    """Per-frame mouth-open flags from the shot's voice audio (real lip sync)."""
    try:
        import numpy as np
        import soundfile as sf
        work = os.path.dirname(os.path.abspath(out_dir))
        meta = json.load(open(os.path.join(work, "voice.json")))
        m = meta[shot_idx] if isinstance(meta, list) else meta["shots"][shot_idx]
        v, sr = sf.read(m["wav"], dtype="float32")
        if v.ndim > 1:
            v = v.mean(axis=1)
        hop = sr / FPS
        rms = np.array([np.sqrt(np.mean(v[int(i * hop):int((i + 1) * hop)] ** 2) + 1e-12)
                        if int(i * hop) < len(v) else 0.0 for i in range(nframes)])
        thr = max(0.012, 0.22 * np.percentile(rms, 95))
        open_ = rms > thr
        out = open_.copy()
        for i in range(1, nframes - 1):  # vary shapes: close briefly mid-word so it chatters naturally
            if open_[i] and open_[i - 1] and open_[i + 1] and rms[i] < rms[i - 1] and rms[i] < rms[i + 1]:
                out[i] = False
        return [bool(x) for x in out]
    except Exception as ex:
        print("lip sync fallback:", ex)
        return [(f // 4) % 2 == 0 for f in range(nframes)]


def key_rot(o, f, x=0.0, y=0.0, z=0.0):
    o.rotation_euler = (x * D2R, y * D2R, z * D2R)
    o.keyframe_insert("rotation_euler", frame=f)


def pose(c, action, t, f, base_loc, face_deg, travel=None, head_yaw=0.0):
    """Set and keyframe the full pose for action at shot-local time t (s), frame f."""
    w = 2 * math.pi
    legL = legR = armL = armR = (0, 0, 0)
    hips_z = 1.0
    torso = (0, 0, 0)
    head = (0, 0, 0)
    loc = list(base_loc)
    if action == "sneak":
        ph = math.sin(w * 0.75 * t)
        legL, legR = (20 * ph, 0, 0), (-20 * ph, 0, 0)
        armL = (-10 * ph - 15, 0, 6)
        armR = (-72 + 6 * math.sin(w * 0.4 * t), 0, -6)
        hips_z = 0.9 + abs(math.cos(w * 0.75 * t)) * 0.03
        torso = (12, 0, 2 * ph)
        head = (-6, 6 * math.sin(w * 0.3 * t), 0)
    elif action == "flash":
        sw = math.sin(w * 0.22 * t)
        armR = (-78, 0, -10 + 14 * sw)
        armL = (-8, 0, 5)
        torso = (3, 0, 6 * sw)
        head = (-2, 0, 10 * sw)
        hips_z = 0.97
    elif action in ("walk", "run"):
        speed = 1.6 if action == "walk" else 2.8
        amp = 32 if action == "walk" else 48
        ph = math.sin(w * speed * 0.5 * t)
        legL, legR = (amp * ph, 0, 0), (-amp * ph, 0, 0)
        armL, armR = (-amp * 0.85 * ph, 0, 4), (amp * 0.85 * ph, 0, -4)
        hips_z = 1.0 + abs(math.cos(w * speed * 0.5 * t)) * (0.06 if action == "walk" else 0.12)
        torso = (-4 if action == "walk" else -14, 0, 3 * ph)
        head = (2 if action == "walk" else 8, 0, -2 * ph)
    elif action == "idle":
        br = math.sin(w * 0.35 * t)
        hips_z = 1.0 + 0.008 * br
        armL, armR = (2 * br, 0, 3), (-2 * br, 0, -3)
        head = (1.5 * br, 3 * math.sin(w * 0.13 * t), 0)
        torso = (0.8 * br, 0, 0)
    elif action == "sad":
        br = math.sin(w * 0.25 * t)
        armL, armR = (-6, 0, -4), (-6, 0, 4)
        head = (22 + 2 * br, 0, 0)
        torso = (8, 0, 0)
        hips_z = 0.98
    elif action == "point":
        ease = min(1.0, t / 0.35)
        armR = (-95 * ease, 0, -10 * ease)
        armL = (4, 0, 3)
        head = (-3, 0, 4)
        torso = (-3, 0, -6 * ease)
    elif action == "laugh":
        b = math.sin(w * 3.5 * t)
        hips_z = 1.0 + 0.02 * abs(b)
        torso = (-8 + 4 * b, 0, 0)
        head = (-12 + 6 * b, 0, 0)
        armL, armR = (-30, 0, 25), (-30, 0, -25)
    elif action == "fix":  # kneel and wrench at bike
        hips_z = 0.6
        legL, legR = (-80, 0, 0), (10, 0, 0)
        torso = (18, 0, 0)
        armR = (-70 + 25 * math.sin(w * 2.2 * t), 0, -8)
        armL = (-55, 0, 6)
        head = (15, 0, 0)
    elif action == "shock":
        ease = min(1.0, t / 0.2)
        armL, armR = (-20 * ease, 35 * ease, 0), (-20 * ease, -35 * ease, 0)
        torso = (-8 * ease, 0, 0)
        head = (-8 * ease, 0, 0)
        hips_z = 1.0 + 0.05 * math.exp(-t * 6) * math.sin(t * 30)
    elif action == "wave":
        armR = (0, 0, 0)
        armR = (-10, 150 + 18 * math.sin(w * 2.2 * t), 0)
        armL = (3, 0, 3)
        head = (-3, 0, 5 * math.sin(w * 0.6 * t))
    elif action == "give":
        ease = min(1.0, t / 0.4)
        armR = (-80 * ease, 0, -6)
        armL = (3, 0, 3)
        head = (-4 * ease, 0, 0)
    elif action == "cheer":
        b = abs(math.sin(w * 1.8 * t))
        hips_z = 1.0 + 0.35 * b
        legL, legR = (-12 * b, 0, 0), (12 * b, 0, 0)
        armL, armR = (0, -150 - 15 * b, 0), (0, 150 + 15 * b, 0)
        head = (-10, 0, 0)
    elif action == "sit_floor":  # fallen / sitting on the ground, legs out front
        br = math.sin(w * 0.3 * t)
        hips_z = 0.42
        legL, legR = (-88, 0, 4), (-84, 0, -6)
        torso = (-6 + br, 0, 0)
        armL, armR = (-18, 0, 18), (-30 + 3 * br, 0, -10)
        head = (14 + 2 * br, 0, 0)
    elif action == "talk":
        n = math.sin(w * 2.6 * t)
        head = (3 * n, 2 * math.sin(w * 0.7 * t), 0)
        armR = (-35 - 12 * math.sin(w * 1.1 * t), 0, -12)
        armL = (-10, 0, 6)
        torso = (-2, 0, 2 * math.sin(w * 0.5 * t))
    c.root.location = (loc[0], loc[1], 0)
    c.root.keyframe_insert("location", frame=f)
    c.root.rotation_euler = (0, 0, face_deg * D2R)
    c.root.keyframe_insert("rotation_euler", frame=f)
    c.hips.location = (0, 0, hips_z)
    c.hips.keyframe_insert("location", frame=f)
    key_rot(c.legL, f, *legL)
    key_rot(c.legR, f, *legR)
    key_rot(c.armL, f, armL[0], -armL[1], armL[2])
    key_rot(c.armR, f, armR[0], armR[1], armR[2])
    key_rot(c.torso, f, *torso)
    key_rot(c.neck, f, head[0], head[1], head[2] + head_yaw)


def smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ coins

def coin_obj(name):
    gold = mat("coin", "#f5b700", 0.22, 1.0, emit="#ffb300", emit_strength=0.6)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.32, depth=0.07, vertices=32)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(gold)
    md = o.modifiers.new("bev", "BEVEL")
    md.width = 0.025
    md.segments = 2
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def coin_flight(o, p0, p1, f0, f1, nframes):
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=0)
    o.hide_render = False
    o.keyframe_insert("hide_render", frame=max(0, f0))
    for f in range(max(0, f0), min(nframes, f1) + 1):
        t = (f - f0) / max(1, f1 - f0)
        e = smooth(t)
        pos = p0.lerp(p1, e) + Vector((0, 0, math.sin(math.pi * e) * 2.2))
        o.location = pos
        o.keyframe_insert("location", frame=f)
        o.rotation_euler = (90 * D2R, 0, f * 0.35)
        o.keyframe_insert("rotation_euler", frame=f)
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=min(nframes, f1) + 1)


def merge_static():
    """Apply modifiers and join every static mesh into one object per material group:
    hundreds of pickets/windows/trees become a handful of meshes, which renders much faster."""
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and o.parent is None]
    if len(meshes) < 2:
        return
    bpy.ops.object.select_all(action="DESELECT")
    for o in meshes:
        o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.join()
    bpy.ops.object.select_all(action="DESELECT")


# ------------------------------------------------------------------ camera presets

def resolve_camera(shot):
    """Explicit cameras pass through; {"preset": ..., "focus": who, "other": who} are computed
    from the actors' positions so new stories frame correctly without hand-tuned coordinates."""
    cam = dict(shot["camera"])
    if "preset" not in cam:
        return cam
    acts = {a["who"]: a for a in shot["actors"]}
    fa = acts.get(cam.get("focus")) or shot["actors"][0]
    s = 1.0
    p0 = Vector((fa["pos"][0], fa["pos"][1], 0))
    p1 = Vector((fa["to"][0], fa["to"][1], 0)) if "to" in fa else p0
    head = 2.75
    pr = cam["preset"]
    V = lambda v: [round(x, 3) for x in v]
    if pr == "wide_push":
        c = (p0 + p1) / 2
        out = dict(**{"from": V(c + Vector((0, -15, 7.5))), "to": V(c + Vector((0, -7.8, 3.3))),
                      "look_from": V(c + Vector((0, 1.4, 2.2))), "look_to": V(c + Vector((0, 0, 2.4))), "lens": 40})
    elif pr == "close":
        out = {"from": V(p1 + Vector((0.6, -5.6, 3.0))), "to": V(p1 + Vector((0.2, -4.6, 3.1))),
               "look_from": V(p1 + Vector((0, 0, head))), "look_to": V(p1 + Vector((0, 0, head + 0.1))), "lens": 45}
    elif pr == "extreme_close":
        out = {"from": V(p1 + Vector((0.4, -3.4, 3.0))), "to": V(p1 + Vector((0.1, -2.9, 2.95))),
               "look_from": V(p1 + Vector((0, 0, head))), "look_to": V(p1 + Vector((0, 0, head))), "lens": 50}
    elif pr == "track":
        out = {"from": V(p0 + Vector((-3.5, -9.5, 2.4))), "to": V(p1 + Vector((-1.0, -9.0, 2.6))),
               "look_from": V(p0 + Vector((0, 0, 1.8))), "look_to": V(p1 + Vector((0, 0, 1.9))), "lens": 36}
    elif pr == "low_hero":
        out = {"from": V(p1 + Vector((0.8, -4.6, 0.7))), "to": V(p1 + Vector((0.3, -3.8, 1.0))),
               "look_from": V(p1 + Vector((0, 0, 2.6))), "look_to": V(p1 + Vector((0, 0, 2.8))), "lens": 30}
    elif pr == "orbit":
        out = {"from": V(p1 + Vector((-4.0, -6.0, 3.2))), "to": V(p1 + Vector((3.5, -6.0, 3.6))),
               "look_from": V(p1 + Vector((0, 0, 2.2))), "look_to": V(p1 + Vector((0, 0, 2.5))), "lens": 32}
    elif pr == "over_shoulder":  # behind `other`, looking at focus
        oa = acts.get(cam.get("other")) or fa
        o = Vector((oa["pos"][0], oa["pos"][1], 0))
        d = (p1 - o)
        d.z = 0
        d.normalize()
        side = Vector((d.y, -d.x, 0)) * 1.9
        out = {"from": V(o - d * 4.4 + side + Vector((0, 0, 3.3))), "to": V(o - d * 3.7 + side + Vector((0, 0, 3.25))),
               "look_from": V(p1 + Vector((0, 0, head))), "look_to": V(p1 + Vector((0, 0, head))), "lens": 42}
    elif pr == "group":
        xs = [a["pos"][0] for a in shot["actors"]]
        ys = [a["pos"][1] for a in shot["actors"]]
        c = Vector((sum(xs) / len(xs), sum(ys) / len(ys), 0))
        span = max(4.0, max(xs) - min(xs))
        dist = span * 1.6 + 4
        out = {"from": V(c + Vector((-2.5, -dist, 3.4))), "to": V(c + Vector((2.0, -dist + 0.8, 3.6))),
               "look_from": V(c + Vector((0, 0, 2.0))), "look_to": V(c + Vector((0, 0, 2.2))), "lens": 30}
    else:
        raise ValueError("unknown camera preset " + pr)
    out["focus"] = cam.get("focus", fa["who"])
    if "lens" in cam:
        out["lens"] = cam["lens"]
    return out


# ------------------------------------------------------------------ main

def build_shot(story, idx, out_dir, nframes, still=False, res=720):
    shot = story["shots"][idx]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _MATS.clear()
    FACE_IMGS.clear()
    sc = bpy.context.scene
    sc.render.fps = FPS
    sc.frame_start = 0
    sc.frame_end = nframes - 1
    rnd = random.Random(7)
    face_dir = os.path.join(os.path.dirname(HERE), "cache", "faces")
    faces.ensure(face_dir)

    time = shot.get("time", "day")
    if shot["set"] in ("interior", "classroom"):
        setup_world("day")
        sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.4
        if shot["set"] == "interior":
            build_interior(time, rnd)
        else:
            import sets2
            sets2.build("classroom", time, rnd, sys.modules[__name__])
    elif shot["set"] in ("park", "school", "shops"):
        import sets2
        setup_world(time)
        sun(time)
        sets2.build(shot["set"], time, rnd, sys.modules[__name__])
    else:
        setup_world(time)
        sun(time)
        build_street(time, rnd)
    thriller = story.get("style") == "thriller"
    if thriller:
        thriller_world(sc, shot, time)
    build_props(shot.get("props"))
    merge_static()

    cast = story["cast"]
    chars = {}
    for a in shot["actors"]:
        c = Char(a["who"], cast[a["who"]], face_dir)
        chars[a["who"]] = (c, a)

    for who in shot.get("flashlight", []):
        if who in chars:
            flashlight(chars[who][0], shot.get("flashlight_energy", 1400))
    track = {"fps": FPS, "frames": nframes, "heads": {}, "w": None, "h": None}
    speaker = shot.get("speaker")
    mouth = voice_envelope(out_dir, idx, nframes) if speaker else None
    spk_pos = None
    if speaker and speaker in chars:
        sa = chars[speaker][1]
        spk_pos = Vector(((sa.get("to") or sa["pos"])[0], (sa.get("to") or sa["pos"])[1], 0))
    for c, a in chars.values():
        p0 = Vector((a["pos"][0], a["pos"][1], 0))
        p1 = Vector((a["to"][0], a["to"][1], 0)) if "to" in a else p0
        anims = [x for x in a["anim"] if x[0] != "expr"]
        exprs = sorted([x for x in a["anim"] if x[0] == "expr"], key=lambda x: x[1])
        move = [x for x in anims if x[0] in ("walk", "run", "sneak")]
        m0, m1 = (move[0][1], move[0][2]) if move else (0, 1)
        if p1 != p0:
            d = p1 - p0
            walk_face = math.degrees(math.atan2(d.x, -d.y))
        blink_seed = rnd.randint(0, 60)
        for f in range(nframes):
            u = f / max(1, nframes - 1)
            t = f / FPS
            act = "idle"
            for name, s0, s1 in anims:
                if s0 <= u <= s1:
                    act = name
            if p1 != p0:
                k = smooth((u - m0) / max(1e-3, m1 - m0)) if move else u
                k = (u - m0) / max(1e-3, m1 - m0) if move else u
                k = max(0.0, min(1.0, k))
                loc = p0.lerp(p1, k)
                face = walk_face if 0 < k < 1 or act in ("walk", "run", "sneak") else a.get("face", walk_face)
                if k >= 1 and "face_after" in a:
                    face = a["face_after"]
            else:
                loc = p0
                face = a.get("face", 0)
            yaw = 0.0
            if spk_pos is not None and c.id != speaker and act in ("idle", "sad", "point", "shock", "give"):
                d = spk_pos - loc
                if d.length > 0.3:
                    want = math.degrees(math.atan2(d.x, -d.y))
                    off = (want - face + 180) % 360 - 180
                    yaw = max(-40.0, min(40.0, off)) * smooth(t / 0.6)
            pose(c, act, t, f, loc, face, head_yaw=yaw)
            expr = "neutral"
            for _, s0, e in exprs:
                if u >= s0:
                    expr = e
            if speaker == c.id and act == "talk" and mouth is not None and mouth[f]:
                expr = "talk"
            elif expr not in ("shocked", "laugh") and (f + blink_seed) % 95 < 4:
                expr = "blink" if expr in ("neutral", "talk") else (
                    "blink_" + expr if expr in ("happy", "sad", "angry", "smirk") else expr)
            if act == "laugh":
                expr = "laugh" if (f // 5) % 2 == 0 else "happy"
            c.set_face(expr, f)

    # coins
    coins = []
    for i, fl in enumerate(shot.get("coin_flights", [])):
        src, dst, at = fl
        dc = chars[dst][0]
        if src == "crowd":
            for k in range(14):
                o = coin_obj(f"coin_crowd{k}")
                start = Vector((rnd.uniform(-6, 6), rnd.uniform(-4, 0), rnd.uniform(1, 3)))
                f0 = int((at + k * 0.012) * nframes)
                coins.append((o, start, dc, f0, f0 + 22))
        else:
            sc_ = chars[src][0]
            o = coin_obj(f"coin{i}")
            coins.append((o, sc_, dc, int(at * nframes), int(at * nframes) + 24))
    pop = [(chars[a["who"]][0], a["coin_pop"]) for a in shot["actors"] if "coin_pop" in a]

    # camera
    cam_cfg = resolve_camera(shot)
    cam_data = bpy.data.cameras.new("cam")
    cam_data.lens = cam_cfg.get("lens", 35)
    cam_data.sensor_width = 36
    cam_data.sensor_fit = "VERTICAL"
    cam_data.sensor_height = 36
    cam = bpy.data.objects.new("cam", cam_data)
    sc.collection.objects.link(cam)
    sc.camera = cam
    tgt = empty("cam_target")
    con = cam.constraints.new("TRACK_TO")
    con.target = tgt
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"
    # soft fill light riding with the camera so faces always read (strong at night, subtle by day)
    bpy.ops.object.light_add(type="POINT", location=(0, 0, 0))
    fill = bpy.context.object
    fill.data.energy = {"night": 1100, "sunset": 450, "dawn": 400}.get(time, 250)
    if shot["set"] in ("interior", "classroom"):
        fill.data.energy = 300
    if thriller:
        fill.data.energy *= 0.55
        fill.data.color = (0.85, 0.9, 1.0)
    fill.data.color = (1.0, 0.95, 0.88)
    fill.data.shadow_soft_size = 1.5
    fill.data.use_shadow = False
    fill.parent = cam
    fill.location = (0.6, 0.8, 0)
    focus_char = chars.get(cam_cfg.get("focus"), (None,))[0]
    if focus_char:
        cam_data.dof.use_dof = True
        cam_data.dof.focus_object = focus_char.head
        cam_data.dof.aperture_fstop = 2.2
    ph = [rnd.uniform(0, 6.28) for _ in range(6)]
    def drift(t, i, amp):  # slow organic "handheld" sway, a few cm
        return amp * (0.6 * math.sin(0.9 * t + ph[i]) + 0.4 * math.sin(2.3 * t + ph[i + 3]))
    hh = cam_cfg.get("handheld", 1.0)
    for f in range(nframes):
        u = smooth(f / max(1, nframes - 1))
        t = f / FPS
        jit = Vector((drift(t, 0, 0.035), drift(t, 1, 0.025), drift(t, 2, 0.03))) * hh
        cam.location = Vector(cam_cfg["from"]).lerp(Vector(cam_cfg["to"]), u) + jit
        cam.keyframe_insert("location", frame=f)
        tgt.location = Vector(cam_cfg["look_from"]).lerp(Vector(cam_cfg["look_to"]), u) + jit * 0.4
        tgt.keyframe_insert("location", frame=f)

    # resolve coin endpoints now that animation exists
    for o, src, dc, f0, f1 in coins:
        sc.frame_set(max(0, f0))
        p0 = src if isinstance(src, Vector) else (src.armR.matrix_world @ Vector((0, 0, -1.0)))
        sc.frame_set(min(nframes - 1, f1))
        p1 = dc.head_world()
        coin_flight(o, p0, p1, f0, f1, nframes)
    for c, at in pop:
        o = coin_obj("coinpop")
        f0 = int(at * nframes)
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=0)
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=f0)
        for f in range(f0, min(nframes, f0 + 30)):
            sc.frame_set(f)
            k = (f - f0) / 30
            o.location = c.head_world() + Vector((0, 0, 0.2 + 0.6 * math.sin(min(1, k * 2) * math.pi / 2)))
            o.keyframe_insert("location", frame=f)
            s = min(1.0, k * 4) * (1.4 - 0.4 * min(1, k * 2))
            o.scale = (s, s, s)
            o.keyframe_insert("scale", frame=f)
            o.rotation_euler = (90 * D2R, 0, f * 0.3)
            o.keyframe_insert("rotation_euler", frame=f)
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=min(nframes, f0 + 30))

    if shot.get("magic"):
        import magic
        magic.build(sys.modules[__name__], shot, chars, nframes, sc)

    # render settings
    r = sc.render
    r.engine = "BLENDER_EEVEE"
    r.resolution_x, r.resolution_y = res, int(res * 16 / 9)
    r.resolution_percentage = 100
    r.film_transparent = False
    e = sc.eevee
    q = json.loads(os.environ.get("MW_EEVEE", "{}"))
    cfg = dict(taa_render_samples=8, use_raytracing=False, shadow_ray_count=1, shadow_step_count=2,
               use_shadows=True, shadow_resolution_scale=0.5)
    cfg.update(q)
    for k, v in cfg.items():
        try:
            setattr(e, k, v)
        except Exception:
            pass
    try:
        sc.view_settings.view_transform = "AgX"
        sc.view_settings.look = "AgX - Punchy"
    except Exception:
        try:
            sc.view_settings.look = "Medium High Contrast"
        except Exception:
            pass
    exposure = {"day": 0.0, "sunset": 0.25, "dawn": 0.45, "night": 0.9}.get(time, 0.0)
    if shot["set"] in ("interior", "classroom"):
        exposure = 0.35
    if thriller:
        exposure -= 0.35
    sc.view_settings.exposure = exposure + shot.get("exposure", 0.0)
    r.image_settings.file_format = "PNG"
    os.makedirs(out_dir, exist_ok=True)

    # 2D tracking of heads for counters/labels
    track["w"], track["h"] = r.resolution_x, r.resolution_y
    for c, a in chars.values():
        if "counter" in a or a["who"] == cam_cfg.get("focus"):
            track["heads"][c.id] = []
    for f in range(nframes):
        sc.frame_set(f)
        for cid in track["heads"]:
            c = chars[cid][0]
            v = world_to_camera_view(sc, cam, c.head_world())
            track["heads"][cid].append([round(v.x, 4), round(1 - v.y, 4), round(v.z, 3)])
    json.dump(track, open(os.path.join(out_dir, "track.json"), "w"))

    if still:
        for frac in (0.05, 0.5, 0.95):
            f = int(frac * (nframes - 1))
            sc.frame_set(f)
            r.filepath = os.path.join(out_dir, f"still_{int(frac * 100):02d}.png")
            bpy.ops.render.render(write_still=True)
        return
    # render only frames that are missing, so an interrupted render resumes
    todo = [f for f in range(nframes) if not os.path.exists(os.path.join(out_dir, f"f_{f:04d}.png"))]
    if not todo:
        return
    sc.frame_start = todo[0]
    sc.frame_end = nframes - 1
    r.filepath = os.path.join(out_dir, "f_####")
    r.use_overwrite = False
    r.use_placeholder = False
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    args = sys.argv[1:]
    story = json.load(open(args[0]))
    idx = int(args[1])
    out_dir = args[2]
    n = int(args[3])
    still = "--still" in args
    res = int(args[args.index("--res") + 1]) if "--res" in args else 720
    build_shot(story, idx, out_dir, n, still=still, res=res)
    print("DONE shot", idx)
