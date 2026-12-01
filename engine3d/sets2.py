"""Extra Maplewick sets: park, school, shops, classroom. Same coordinate conventions as the street:
camera looks toward +Y, actors stand around y = 1..6, x = -5..5, ground at z = 0."""
import math


def build(name, time, rnd, b):
    night = time == "night"
    if name == "classroom":
        return classroom(b)
    ground = b.noisy_mat("grass2", "#4c8f3a", "#6db352", 3.0)
    b.box("ground", (200, 200, 0.2), (0, 40, -0.1), ground, bevel=0)
    hill = b.mat("hill", "#6f9e5b" if not night else "#24402a", 0.95)
    for i, x in enumerate(range(-60, 61, 24)):
        b.box("hill", (30, 10, 6 + (i % 3) * 3), (x, 48, 0), hill, bevel=2.5, origin="bottom", segs=4)
    for k in range(24):
        b.tree(rnd.uniform(-50, 50), rnd.uniform(24, 38), rnd.uniform(1.2, 1.8), rnd)
    {"park": park, "school": school, "shops": shops}[name](time, rnd, b, night)


def path_strip(b, y, w=200, d=2.2):
    b.box("path", (w, d, 0.04), (0, y, 0), b.noisy_mat("gravel", "#d8cdb6", "#c4b796", 25, 0.9),
          bevel=0, origin="bottom")


def park(time, rnd, b, night):
    path_strip(b, 1.0, d=3.0)
    for x in (-9, -5.5, 6, 10, -13, 14):
        b.tree(x, rnd.uniform(6.5, 9.5), rnd.uniform(1.0, 1.4), rnd)
    wood = b.mat("bench", "#8a5a34", 0.7)
    iron = b.mat("iron", "#2f3640", 0.4, 0.6)
    for x in (-3.5, 4.2):  # benches
        b.box("seat", (2.2, 0.6, 0.12), (x, 3.4, 0.6), wood, bevel=0.03, origin="bottom")
        b.box("back", (2.2, 0.1, 0.6), (x, 3.7, 0.75), wood, bevel=0.03, origin="bottom")
        for dx in (-0.9, 0.9):
            b.box("leg", (0.1, 0.5, 0.6), (x + dx, 3.4, 0), iron, bevel=0.01, origin="bottom")
    # playground: slide + swings
    red, blue = b.mat("slide", "#e63946", 0.4), b.mat("swingbar", "#3a86ff", 0.4)
    b.box("platform", (1.6, 1.6, 0.15), (-1.0, 8.0, 1.8), blue, bevel=0.03, origin="bottom")
    for dx in (-0.7, 0.7):
        for dy in (-0.7, 0.7):
            b.cyl("post", 0.07, 1.8, (-1.0 + dx, 8.0 + dy, 0.9), blue, verts=10)
    b.box("slide", (1.0, 3.2, 0.1), (0.6, 7.2, 0.95), red, bevel=0.03, rot=(0.62, 0, -1.2))
    b.cyl("swingtop", 0.08, 4.0, (5.0, 8.5, 2.6), blue, rot=(0, math.pi / 2, 0), verts=10)
    for dx in (-2.0, 2.0):
        b.box("sleg", (0.12, 0.12, 2.8), (5.0 + dx, 8.5, 0), blue, bevel=0.02, origin="bottom")
    for dx in (-0.8, 0.8):
        b.box("rope", (0.03, 0.03, 1.8), (5.0 + dx - 0.3, 8.5, 0.8), iron, bevel=0, origin="bottom")
        b.box("rope", (0.03, 0.03, 1.8), (5.0 + dx + 0.3, 8.5, 0.8), iron, bevel=0, origin="bottom")
        b.box("swingseat", (0.8, 0.35, 0.08), (5.0 + dx, 8.5, 0.75), b.mat("black", "#222222", 0.6), bevel=0.02)
    # pond
    water = b.mat("water", "#3f8fd6", 0.08, emit="#2a6fb0", emit_strength=0.15)
    b.box("pond", (6.0, 3.5, 0.06), (-9.0, 11.0, 0.0), water, bevel=0.8, origin="bottom", segs=4)
    for k in range(10):
        b.box("flower", (0.25, 0.25, 0.25), (rnd.uniform(-7, 7), rnd.uniform(4.5, 6.0), 0),
              b.mat("fl" + str(k % 3), ["#ff6b9a", "#ffd23f", "#ffffff"][k % 3], 0.6), bevel=0.06, origin="bottom")
    for x in (-8, 8):
        b.lamppost(x, 2.8, night)


def school(time, rnd, b, night):
    b.box("road", (200, 8.5, 0.06), (0, -5.0, 0.0), b.noisy_mat("asphalt", "#3a3d44", "#4a4e57", 40, 0.9),
          bevel=0, origin="bottom")
    path_strip(b, 0.6)
    brick = b.mat("schoolbrick", "#b5523b", 0.85)
    trim = b.mat("trim", "#fdfcf7", 0.6)
    b.box("school", (22, 8, 7.5), (0, 13, 0), brick, bevel=0.05, origin="bottom")
    b.box("roofline", (22.6, 8.6, 0.5), (0, 13, 7.5), trim, bevel=0.05, origin="bottom")
    b.box("tower", (4, 4, 4), (0, 10.5, 7.5), brick, bevel=0.05, origin="bottom")
    b.prism_roof("towerroof", 4.6, 4.6, 2.2, (0, 10.5, 11.5), b.mat("roofgrey", "#5c4b51", 0.7))
    b.cyl("clockface", 1.2, 0.2, (0, 8.45, 9.5), b.mat("clock", "#fffdf2", 0.4), rot=(math.pi / 2, 0, 0), verts=32)
    lit = night
    glass = b.mat("sglass" + str(lit), "#ffd27a" if lit else "#9ecfff", 0.1,
                  emit="#ffc35a" if lit else None, emit_strength=2.5 if lit else 0.0)
    for x in (-8.5, -5, 5, 8.5):
        for z in (1.4, 4.3):
            b.box("swin", (2.2, 0.15, 1.7), (x, 8.95, z), glass, bevel=0.02, origin="bottom")
            b.box("swinf", (2.5, 0.12, 2.0), (x, 8.98, z - 0.15), trim, bevel=0.02, origin="bottom")
    b.box("doors", (3.2, 0.2, 3.0), (0, 8.95, 0.6), b.mat("sdoor", "#1d3557", 0.5), bevel=0.03, origin="bottom")
    for k in range(3):
        b.box("step", (6 - k, 1.2 + k * 0.0, 0.2), (0, 8.2 - k * 0.6, k * 0.2), b.mat("step", "#b8b8b8", 0.9),
              bevel=0.02, origin="bottom")
    b.cyl("flagpole", 0.07, 7, (-7.5, 6.5, 3.5), b.mat("pole", "#cfd4da", 0.3, 0.8), verts=10)
    b.box("flag", (1.6, 0.05, 1.0), (-6.7, 6.5, 6.0), b.mat("flag", "#2a9d8f", 0.7), bevel=0.0, origin="bottom")
    yellow = b.mat("bus", "#ffc300", 0.45)
    b.box("bus", (9, 2.6, 2.8), (9.5, -3.2, 0.4), yellow, bevel=0.25, origin="bottom", segs=4)
    for x in (6.5, 12.5):
        b.cyl("wheel", 0.55, 0.5, (x, -1.9, 0.55), b.mat("tire", "#1e1e1e", 0.8), rot=(math.pi / 2, 0, 0))
    for k in range(5):
        b.box("buswin", (1.3, 0.1, 0.9), (6.2 + k * 1.6, -1.88, 2.0), b.mat("glass", "#9ecfff", 0.1),
              bevel=0.02, origin="bottom")
    for x in (-12, 12):
        b.tree(x, 6.5, 1.2, rnd)


def shops(time, rnd, b, night):
    b.box("road", (200, 8.5, 0.06), (0, -5.0, 0.0), b.noisy_mat("asphalt", "#3a3d44", "#4a4e57", 40, 0.9),
          bevel=0, origin="bottom")
    b.box("sidewalk", (200, 7.5, 0.14), (0, 3.0, 0), b.noisy_mat("sidewalk", "#cfcac2", "#bdb7ad", 20, 0.85),
          bevel=0, origin="bottom")
    names = [("#e76f51", "#264653"), ("#2a9d8f", "#e9c46a"), ("#f4a261", "#3d405b"), ("#8ecae6", "#023047"),
             ("#cdb4db", "#6d597a")]
    for i, x in enumerate((-16, -8, 0, 8, 16)):
        wall, awn = names[i]
        b.box("shop", (7.6, 6, 5.5), (x, 9.8, 0), b.mat("shopwall" + wall, wall, 0.8), bevel=0.04, origin="bottom")
        glass = b.mat("shopglass" + str(night), "#ffe7a8" if night else "#bfe3ff", 0.08,
                      emit="#ffd37a" if night else "#d9efff", emit_strength=2.5 if night else 0.4)
        b.box("window", (5.2, 0.12, 2.4), (x - 0.6, 6.75, 0.6), glass, bevel=0.02, origin="bottom")
        b.box("sdoor", (1.3, 0.14, 2.6), (x + 2.8, 6.75, 0), b.mat("door", "#6d4c41", 0.5), bevel=0.02, origin="bottom")
        for k in range(8):  # striped awning
            c = awn if k % 2 == 0 else "#fdfcf7"
            b.box("awn", (0.95, 1.4, 0.12), (x - 3.33 + k * 0.95, 6.1, 3.2), b.mat("awn" + c, c, 0.7),
                  bevel=0.0, origin="bottom", rot=(-0.35, 0, 0))
        b.box("sign", (5.5, 0.15, 0.9), (x, 6.72, 4.2), b.mat("sign", "#fffaf0", 0.6), bevel=0.04, origin="bottom")
        if night:
            b.point_light((x, 5.5, 3.0), "#ffcf7a", 120, 0.3)
    for x in (-12, -4, 4, 12):
        b.lamppost(x, 0.2, night)
        b.box("planter", (1.2, 1.2, 0.6), (x + 2, 1.0, 0), b.mat("planter", "#8a5a34", 0.8), bevel=0.05, origin="bottom")
        b.box("plant", (1.0, 1.0, 0.8), (x + 2, 1.0, 0.6), b.mat("leaf0", "#4f9a44", 0.8), bevel=0.25, origin="bottom",
              segs=3)


def classroom(b):
    import bpy
    floor = b.noisy_mat("lino", "#c9b48a", "#b8a273", 8, 0.7)
    b.box("floor", (16, 12, 0.2), (0, 1, -0.1), floor, bevel=0)
    wallm = b.mat("cwall", "#cfe3d4", 0.9)
    b.box("backwall", (16, 0.3, 7), (0, 5.5, 0), wallm, bevel=0, origin="bottom")
    b.box("lwall", (0.3, 12, 7), (-7.5, 1, 0), wallm, bevel=0, origin="bottom")
    b.box("rwall", (0.3, 12, 7), (7.5, 1, 0), wallm, bevel=0, origin="bottom")
    b.box("ceiling", (16, 12, 0.2), (0, 1, 7.0), b.mat("ceil", "#f4f1ea", 0.9), bevel=0, origin="bottom")
    b.box("board", (8, 0.2, 2.6), (0, 5.3, 1.8), b.mat("chalk", "#2f5d46", 0.9), bevel=0.02, origin="bottom")
    b.box("boardframe", (8.4, 0.15, 3.0), (0, 5.35, 1.6), b.mat("frame", "#8a5a34", 0.6), bevel=0.03, origin="bottom")
    b.box("clock", (0.9, 0.12, 0.9), (5.4, 5.3, 4.6), b.mat("cl", "#fffdf2", 0.4), bevel=0.3, origin="bottom", segs=4)
    desk = b.mat("desk", "#d9a066", 0.6)
    legm = b.mat("deskleg", "#5c6670", 0.4, 0.6)
    for x in (-4.5, -1.5, 1.5, 4.5):
        for y in (-0.5, 2.0):
            b.box("desk", (1.8, 1.0, 0.1), (x, y, 1.0), desk, bevel=0.02, origin="bottom")
            for dx in (-0.8, 0.8):
                b.box("dl", (0.08, 0.08, 1.0), (x + dx, y, 0), legm, bevel=0.0, origin="bottom")
    b.box("teacherdesk", (3, 1.4, 1.1), (-4.8, 4.0, 0), b.mat("tdesk", "#8a5a34", 0.6), bevel=0.04, origin="bottom")
    for x in (-6.2, 6.2):
        b.box("cwin", (0.2, 2.4, 2.0), (x * 1.18, 1.5, 2.0), b.mat("cglass", "#d9efff", 0.1, emit="#e9f4ff",
                                                                     emit_strength=2.0), bevel=0, origin="bottom")
    bpy.ops.object.light_add(type="AREA", location=(0, -1, 6.5))
    a = bpy.context.object
    a.data.size = 12
    a.data.energy = 600
    a.data.color = (1.0, 0.97, 0.92)
    a.data.use_shadow = False
    a.location = (0, -1, 6.8)
