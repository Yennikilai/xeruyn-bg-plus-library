"""BG-A02 私人AI研究室: 纯程序建模(无外部素材)。
用法: blender -b --factory-startup --python blender_a02.py -- <out.png> <samples> <percent> [out.blend]
屏幕与面板内容为示意图形，不代表真实实验数据。单位: 米; 相机朝 +Y。"""
import math, random, sys
import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
OUT, SAMPLES, PCT = argv[0], int(argv[1]), int(argv[2])
BLEND = argv[3] if len(argv) > 3 else None
rng = random.Random(2)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def mat(name, color, rough=.5, metal=0., emit=None, power=0., alpha=1., trans=0.):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["Alpha"].default_value = alpha
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = power
    return m


def noisy(m, scale, c1, c2):
    nt = m.node_tree
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = 8
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    r = nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .38, .68
    r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*c1, 1), (*c2, 1)
    nt.links.new(n.outputs["Fac"], r.inputs["Fac"])
    nt.links.new(r.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


wall = noisy(mat("wall", (.2, .21, .23), .75), 1.6, (.17, .18, .2), (.21, .22, .245))
floor = noisy(mat("floor", (.06, .06, .065), .28), 2.5, (.045, .045, .05), (.08, .08, .088))
white = mat("white", (.74, .75, .77), .35)
slab = noisy(mat("slab", (.8, .8, .8), .14), 3.5, (.55, .56, .58), (.82, .82, .83))
black = mat("black", (.012, .012, .014), .45)
fabric = noisy(mat("fabric", (.015, .015, .017), .9), 180, (.006, .006, .007), (.03, .03, .034))
metal = mat("metal", (.55, .57, .6), .25, 1)
glass = mat("glass", (.8, .88, .9), .03, trans=1)
leaf = mat("leaf", (.035, .13, .04), .5)
lav = mat("lav", (.4, .3, .8), .5, emit=(.45, .32, 1), power=5)
cyan = mat("cyan", (.2, .6, .7), .5, emit=(.18, .72, .9), power=3.2)
warm = mat("warm", (1, .7, .45), .5, emit=(1, .62, .33), power=6)
dim = mat("dim", (.01, .015, .025), .15, emit=(.012, .022, .04), power=1)
ui = mat("ui", (.3, .4, .6), .4, emit=(.22, .36, .75), power=1.6)
ui2 = mat("ui2", (.5, .5, .55), .4, emit=(.55, .58, .68), power=1)
teal = mat("teal", (.1, .5, .4), .4, emit=(.1, .62, .48), power=1.5)


def link(o, m):
    o.data.materials.append(m)
    return o


def box(x, y, z, sx, sy, sz, m, bevel=.008, rz=0., rx=0.):
    bpy.ops.mesh.primitive_cube_add(location=(x, y, z), rotation=(rx, 0, rz))
    o = bpy.context.object
    o.scale = (sx / 2, sy / 2, sz / 2)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        md = o.modifiers.new("b", "BEVEL")
        md.width, md.segments = min(bevel, min(sx, sy, sz) * .45), 4
        for p in o.data.polygons:
            p.use_smooth = True
    return link(o, m)


def cyl(x, y, z, r, d, m, rot=(0, 0, 0), v=48):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=(x, y, z), rotation=rot)
    o = bpy.context.object
    bpy.ops.object.shade_auto_smooth()
    return link(o, m)


def ball(x, y, z, r, m, sc3=(1, 1, 1), rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, y, z), rotation=rot, segments=24, ring_count=12)
    o = bpy.context.object
    o.scale = sc3
    bpy.ops.object.shade_smooth()
    return link(o, m)


def torus(x, y, z, R, r, m, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(location=(x, y, z), major_radius=R, minor_radius=r, rotation=rot,
                                     major_segments=64, minor_segments=10)
    return link(bpy.context.object, m)


def tube(points, r, m):
    cu = bpy.data.curves.new("c", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", r, 4
    s = cu.splines.new("BEZIER")
    s.bezier_points.add(len(points) - 1)
    for bp, p in zip(s.bezier_points, points):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    o = bpy.data.objects.new("t", cu)
    sc.collection.objects.link(o)
    return link(o, m)


def bump(m, scale, strength, dist=.004):
    nt = m.node_tree
    n, b, tc = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeBump"), nt.nodes.new("ShaderNodeTexCoord")
    n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = scale, 6
    b.inputs["Strength"].default_value, b.inputs["Distance"].default_value = strength, dist
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    nt.links.new(n.outputs["Fac"], b.inputs["Height"])
    nt.links.new(b.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])
    return m


def planks(m):
    nt = m.node_tree
    new, ln = nt.nodes.new, nt.links.new
    tc, mp, br = new("ShaderNodeTexCoord"), new("ShaderNodeMapping"), new("ShaderNodeTexBrick")
    gr, gm = new("ShaderNodeTexNoise"), new("ShaderNodeMapping")
    ln(tc.outputs["Object"], mp.inputs["Vector"])
    mp.inputs["Rotation"].default_value = (0, 0, math.pi / 2)
    ln(mp.outputs["Vector"], br.inputs["Vector"])
    br.inputs["Scale"].default_value = 1
    br.inputs["Brick Width"].default_value, br.inputs["Row Height"].default_value = 1.3, .16
    br.inputs["Mortar Size"].default_value = .0018
    br.inputs["Color1"].default_value = (.17, .095, .05, 1)
    br.inputs["Color2"].default_value = (.115, .062, .034, 1)
    br.inputs["Mortar"].default_value = (.02, .012, .008, 1)
    ln(tc.outputs["Object"], gm.inputs["Vector"])
    gm.inputs["Scale"].default_value = (60, 2.5, 1)
    ln(gm.outputs["Vector"], gr.inputs["Vector"])
    gr.inputs["Detail"].default_value = 8
    mix = new("ShaderNodeMix")
    mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
    mix.inputs[0].default_value = .75
    rm = new("ShaderNodeMapRange")
    rm.inputs["From Min"].default_value, rm.inputs["From Max"].default_value = .3, .7
    rm.inputs["To Min"].default_value, rm.inputs["To Max"].default_value = .55, 1.25
    ln(gr.outputs["Fac"], rm.inputs["Value"])
    ln(br.outputs["Color"], mix.inputs[6])
    ln(rm.outputs["Result"], mix.inputs[7])
    ln(mix.outputs[2], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def netting(m, freq=95.0, open_ratio=.5):
    nt = m.node_tree
    new, ln = nt.nodes.new, nt.links.new
    tc, sep = new("ShaderNodeTexCoord"), new("ShaderNodeSeparateXYZ")
    ln(tc.outputs["Object"], sep.inputs[0])

    def op(kind, a, b=None):
        n = new("ShaderNodeMath")
        n.operation = kind
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                ln(v, n.inputs[i])
        return n.outputs[0]

    lines = [op("GREATER_THAN", op("FRACT", op("MULTIPLY", sep.outputs[a], freq)), open_ratio) for a in (0, 2)]
    ln(op("MAXIMUM", *lines), nt.nodes["Principled BSDF"].inputs["Alpha"])
    return m


wall = bump(wall, 45, .35)
fabric = bump(fabric, 260, .9, .002)
white = bump(white, 120, .08)
floor = planks(bump(mat("wood", (.14, .08, .045), .32), 30, .12))
net = netting(mat("net", (.02, .02, .023), .55))
wood = planks(mat("wood2", (.14, .08, .045), .4))
paper = bump(mat("paper", (.62, .6, .55), .85), 200, .2)
ceramic = mat("ceramic", (.06, .09, .11), .18)
coffee = mat("coffee", (.03, .012, .004), .08)
leather = bump(mat("leather", (.09, .045, .025), .45), 300, .5, .002)

# ---- 房间 ----
box(0, 1.5, -.05, 7, 8, .1, floor, 0)
box(0, 3.05, 1.6, 7, .1, 3.4, wall, 0)
box(-2.05, 1.0, 1.6, .1, 6, 3.4, wall, 0)
box(2.25, 1.0, 1.6, .1, 6, 3.4, wall, 0)
box(0, 1.0, 3.25, 7, 6, .1, wall, 0)
for x in (-1.0, .25, 1.45):                      # 墙板缝
    box(x, 2.995, 1.6, .012, .01, 3.2, black, 0)
box(0, 2.96, 2.82, 4.4, .05, .03, lav, 0)        # 顶部淡紫灯槽
box(-1.97, 1.6, 2.82, .03, 2.8, .03, lav, 0)
box(0, 2.98, .06, 4.4, .03, .02, cyan, 0)

WX = .05
# ---- 实验观察窗: 后墙中部, 环形原型装置(概念装置) ----
box(WX, 2.97, 2.08, 1.12, .05, 1.0, black, .02)
box(WX, 2.935, 2.08, 1.04, .02, .92, dim, 0)
for i, R in enumerate((.34, .25, .16)):
    torus(WX, 2.9, 2.1, R, .006, (cyan, lav, cyan)[i], (math.pi / 2 + .12 * i, .2 * i, 0))
nodes = [Vector((WX + math.cos(a) * rr, 2.89, 2.1 + math.sin(a) * rr))
         for a, rr in ((rng.uniform(0, 6.28), rng.choice((.16, .25, .34))) for _ in range(16))]
for i, p in enumerate(nodes):
    ball(*p, .011, ui2)
    tube([p, nodes[(i * 5 + 3) % len(nodes)]], .0014, ui)

# ---- 左墙实验面板 ----
for k, (y, z) in enumerate(((1.55, 2.05), (2.35, 2.05), (2.35, 1.42))):
    box(-1.985, y, z, .035, .68, .5, black, .012)
    box(-1.962, y, z, .008, .63, .45, dim, 0)
    for j in range(11):
        h = rng.uniform(.05, .28) if k != 1 else .012
        zz = z - .17 + h / 2 if k != 1 else z - .18 + j * .035
        yy = y - .26 + j * .052 if k != 1 else y - .1 + rng.uniform(-.1, .1)
        box(-1.955, yy, zz, .004, .028 if k != 1 else rng.uniform(.15, .38), h, (ui, teal, ui2)[(j + k) % 3], 0)

before = set(sc.collection.all_objects)
# ---- 后墙左侧实验面板(示意图形) ----
for k, (px, pz, pw, ph) in enumerate(((-1.52, 2.22, .6, .42), (-.92, 2.22, .42, .42), (-1.31, 1.73, 1.02, .4))):
    box(px, 2.975, pz, pw, .04, ph, black, .012)
    box(px, 2.95, pz, pw - .05, .008, ph - .05, dim, 0)
    if k == 1:
        for R in (.06, .1, .14):
            torus(px, 2.94, pz, R, .0025, ui)
        tube([(px, 2.94, pz), (px + .1, 2.94, pz + .09)], .003, teal)
    else:
        n = 14 if k == 0 else 26
        for j in range(n):
            h = rng.uniform(.04, ph - .14)
            box(px - pw / 2 + .06 + j * (pw - .12) / (n - 1), 2.94, pz - ph / 2 + .06 + h / 2,
                .016, .004, h, (ui, teal, ui2)[(j // 3 + k) % 3], 0)

# ---- 实验桌 + 双屏 (画面左后方) ----
box(-1.02, 2.12, .76, 1.85, .78, .055, slab, .012)
for x in (-1.86, -.18):
    box(x, 2.12, .37, .06, .68, .73, white, .01)
box(-1.02, 2.5, .73, 1.8, .02, .012, lav, 0)


def monitor(x, y, rz, kind):
    w, h, z = .74, .44, 1.2
    c, s = math.cos(rz), math.sin(rz)

    def at(dx, dz, dy):
        return (x + dx * c - dy * s, y + dx * s + dy * c, z + dz)

    box(*at(0, 0, 0), w, .028, h, black, .008, rz)
    box(*at(0, 0, -.017), w - .03, .004, h - .03, dim, 0, rz)

    def r(dx, dz, sx, sz, m, d=-.021):
        box(*at(dx, dz, d), sx, .002, sz, m, 0, rz)

    r(0, .175, .68, .018, ui2)
    if kind == "graph":
        pts = [(-.27 + .135 * i, .02 + j * .085 + rng.uniform(-.02, .02)) for i in range(5) for j in (-1, 0, 1)
               if not (i in (0, 4) and j)]
        for a, b in zip(pts, pts[1:]):
            tube([at(a[0], a[1], -.022), at(b[0], b[1], -.022)], .0016, ui)
        for p in pts:
            r(p[0], p[1], .052, .03, rng.choice((ui, teal, ui2)), -.024)
        for i in range(3):
            r(-.17 + i * .012, -.14 - i * .028, .3 - i * .05, .008, ui2)
    else:
        for i in range(13):
            ww = rng.uniform(.08, .36)
            r(-.31 + ww / 2 + (.03 if i % 4 else 0), .135 - i * .022, ww, .007, (ui2, ui, teal)[i % 3])
        pts = [at(-.28 + i * .05, -.17 + .015 * i * .35 + rng.uniform(-.012, .012), -.022) for i in range(12)]
        tube(pts, .002, teal)
    cyl(*at(0, -.29, .03), .022, .16, metal)
    box(x - .03 * s, y + .03 * c, .795, .24, .17, .016, metal, .006, rz)


monitor(-1.46, 2.22, math.radians(17), "graph")
monitor(-.68, 2.34, math.radians(3), "code")
box(-1.18, 1.9, .8, .48, .16, .022, white, .008)             # 键盘
for i in range(13):
    for j in range(4):
        box(-1.39 + i * .035, 1.845 + j * .036, .815, .029, .029, .012, ui2 if (i, j) == (12, 3) else white, .003)
box(-.82, 1.9, .805, .07, .11, .035, white, .017)            # 鼠标
cyl(-1.78, 1.95, .86, .045, .14, white)                      # 暖光桌灯
cyl(-1.78, 1.95, .955, .047, .05, warm)
# 显微观察台(研究道具)
box(-.36, 2.02, .805, .17, .2, .03, white, .01)
tube([(-.36, 2.08, .82), (-.36, 2.1, .98), (-.36, 2.03, 1.04)], .016, white)
cyl(-.36, 2.0, 1.01, .028, .1, metal, (math.radians(25), 0, 0))
box(-.36, 1.99, .9, .11, .1, .012, black)
for i in range(4):                                           # 样品瓶
    cyl(-.6 + i * .055, 2.3, .85, .019, .12, glass)
    cyl(-.6 + i * .055, 2.3, .82, .015, .05, (cyan, lav, teal, cyan)[i])

for o in set(sc.collection.all_objects) - before:
    o.location.x += .2

# ---- 右侧内嵌展示柜 + 服务器(研究设备) ----
cx = 1.14
box(cx, 2.93, 1.55, 1.0, .06, 2.4, white, .004)
for x in (cx - .5, cx + .5):
    box(x, 2.76, 1.55, .035, .36, 2.4, white, .006)
for z in (.36, .92, 1.45, 1.98, 2.52):
    box(cx, 2.76, z, 1.0, .36, .035, white, .006)
    if z > .4:
        box(cx, 2.62, z - .026, .9, .012, .01, warm, 0)
box(cx, 2.58, .2, 1.03, .03, .34, white, .006)
for i in range(7):                                            # 服务器单元
    z = .97 + i * .062
    box(cx - .17, 2.72, z + .02, .52, .28, .054, black, .006)
    for j in range(9):
        box(cx - .38 + j * .024, 2.576, z + .02, .012, .004, .022, metal, 0)
    box(cx + .03, 2.576, z + .02, .012, .004, .012, (teal, teal, cyan, lav)[i % 4], 0)
x = cx - .38
for i in range(9):                                            # 书
    w, h = rng.uniform(.028, .05), rng.uniform(.24, .34)
    box(x, 2.76, 2.0 + h / 2, w, .2, h, rng.choice((white, black, metal, wall)), .004)
    x += w + .005
torus(cx + .27, 2.72, 2.13, .09, .016, metal)                 # 原型收藏
ball(cx + .27, 2.72, 2.13, .038, lav)
box(cx - .2, 2.74, 1.55, .2, .18, .17, glass, .01)
ball(cx - .2, 2.74, 1.54, .045, cyan, (1, 1, .8))
box(cx + .24, 2.74, 1.5, .24, .18, .07, white, .025)


def plant(x, y, z, scale, n):
    cyl(x, y, z + .07 * scale, .07 * scale, .14 * scale, white)
    for _ in range(n):
        a, rr, h = rng.uniform(0, 6.28), rng.uniform(0, .12) * scale, rng.uniform(.13, .38) * scale
        p = (x + math.cos(a) * rr, y + math.sin(a) * rr, z + h)
        tube([(x, y, z + .13 * scale), p], .0025 * scale, leaf)
        ball(*p, .045 * scale, leaf, (1, .5, .09), (rng.uniform(-.7, .7), rng.uniform(-.7, .7), a))


plant(cx + .22, 2.72, .94, .8, 28)
plant(-1.64, 2.34, .79, .85, 30)
plant(-.43, .15, .56, 1.0, 38)                                # 左下前景绿植(虚化)
box(-.56, .15, .53, .4, .36, .05, slab, .015)
box(-.56, .15, .255, .34, .3, .51, white, .012)
box(.25, 1.25, .004, 1.7, 1.4, .008, noisy(mat("rug", (.1, .1, .12), .95), 90, (.07, .07, .085), (.15, .15, .175)), .003)

# ---- 黑色人体工学椅 (中右, 面向镜头) ----
X, Y = .34, 1.22


def loop(pts, r, m):
    tube(pts + [pts[0]], r, m)


def lean(z):
    return Y + .2 + (z - .55) * .16


def curved(profile, m, bow=1.1, nu=28, sub=6):
    """profile: [(z, 半宽)] 自下而上; 两侧向前包。返回边框点。"""
    rows = []
    for (z0, w0), (z1, w1) in zip(profile, profile[1:]):
        rows += [(z0 + (z1 - z0) * k / sub, w0 + (w1 - w0) * k / sub) for k in range(sub)]
    rows.append(profile[-1])
    verts = []
    for z, hw in rows:
        for i in range(nu + 1):
            a = -hw + 2 * hw * i / nu
            verts.append((X + a, lean(z) - bow * a * a, z))
    n = nu + 1
    faces = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i)
             for j in range(len(rows) - 1) for i in range(nu)]
    me = bpy.data.meshes.new("curved")
    me.from_pydata(verts, [], faces)
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new("curved", me)
    sc.collection.objects.link(o)
    link(o, m)
    left = [verts[j * n] for j in range(0, len(rows), 3)]
    right = [verts[j * n + nu] for j in range(0, len(rows), 3)]
    top = [verts[(len(rows) - 1) * n + i] for i in range(4, nu - 3, 5)]
    bottom = [verts[i] for i in range(4, nu - 3, 5)]
    return left + top + right[::-1] + bottom[::-1]


rim = curved([(.6, .17), (.68, .225), (.84, .24), (1.0, .26), (1.12, .25), (1.2, .2), (1.24, .13)], net)
loop(rim, .017, black)
rim = curved([(1.31, .13), (1.37, .155), (1.42, .14), (1.45, .09)], net)
loop(rim, .013, black)
box(X, lean(.77) + .012, .77, .3, .03, .09, leather, .014)
tube([(X - .22, lean(.78) - .05, .78), (X, lean(.77) + .03, .77), (X + .22, lean(.78) - .05, .78)], .012, black)
tube([(X, lean(.66) + .04, .66), (X, lean(1.0) + .07, 1.0), (X, lean(1.34) + .025, 1.34)], .02, black)
box(X, Y, .5, .52, .5, .095, fabric, .047)
box(X, Y, .45, .46, .44, .035, black, .015)
tube([(X + .22, Y - .02, .45), (X + .33, Y - .05, .43)], .008, black)
for s in (-1, 1):
    box(X + s * .32, Y - .03, .71, .085, .33, .04, black, .018)
    tube([(X + s * .32, Y, .69), (X + s * .31, Y + .04, .55), (X + s * .22, Y + .05, .47)], .019, black)
cyl(X, Y, .3, .032, .34, metal)
box(X, Y, .44, .2, .2, .05, black, .015)
for i in range(5):
    a = i * 2 * math.pi / 5 + .3
    ex, ey = X + math.cos(a) * .32, Y + math.sin(a) * .32
    tube([(X, Y, .16), (ex, ey, .085)], .022, metal)
    cyl(ex, ey, .037, .037, .045, black, (math.pi / 2, 0, a + 1.57))

# ---- 生活细节(桌面已整体右移0.2) ----
cyl(-.55, 1.88, .842, .038, .105, ceramic)                    # 马克杯
cyl(-.55, 1.88, .893, .032, .004, coffee)
torus(-.505, 1.88, .845, .026, .007, ceramic)
box(-1.5, 1.87, .797, .2, .27, .018, leather, .005, math.radians(14))   # 笔记本
box(-1.5, 1.87, .807, .185, .25, .004, paper, 0, math.radians(14))
tube([(-1.55, 1.8, .815), (-1.43, 1.93, .815)], .005, metal)
for i, (m_, dz) in enumerate(((ceramic, 0), (paper, .03), (leather, .058))):  # 叠书
    box(-.3, 2.3, .803 + dz, .22 - i * .02, .17 - i * .012, .028, m_, .004, math.radians(-8 + i * 7))
for dx, col in ((0, paper), (.07, warm)):                      # 便签
    box(-1.2 + dx, 2.29, 1.0 - dx, .055, .003, .055, col if col is paper else paper, 0, math.radians(3))
tube([(-1.18, 1.99, .79), (-1.05, 2.15, .79), (-.9, 2.3, .792), (-.82, 2.5, .77), (-.8, 2.55, .3)], .004, black)
tube([(-.5, 2.38, .79), (-.42, 2.52, .76), (-.36, 2.55, .35), (-.5, 2.5, .02), (-.9, 2.4, .012)], .006, black)
box(-1.18, 1.9, .789, .8, .3, .004, leather, .002)             # 桌垫
# 耳机挂在展示柜
cyl(cx - .02, 2.72, .405, .075, .014, metal)
torus(cx - .02, 2.72, .6, .1, .014, black)
for sx in (-.1, .1):
    cyl(cx - .02 + sx, 2.72, .55, .05, .045, leather, (0, math.pi / 2, 0))
tube([(cx - .02, 2.72, .7), (cx - .02, 2.76, .55), (cx - .02, 2.74, .41)], .008, metal)
box(cx + .27, 2.74, .45, .2, .2, .13, wood, .008)
box(cx + .25, 2.74, 1.58, .14, .1, .22, wood, .006)
box(cx + .25, 2.685, 1.58, .105, .006, .18, paper, 0)
# 左墙窗帘(增加层次与居住感)
cu = [(-1.93 + .055 * math.sin(i * 1.9), .55 + i * .055, 0) for i in range(34)]
verts = [(x, y, z) for z in (0.02, 3.18) for x, y, _ in cu]
n = len(cu)
me = bpy.data.meshes.new("curtain")
me.from_pydata(verts, [], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)])
for p_ in me.polygons:
    p_.use_smooth = True
o = bpy.data.objects.new("curtain", me)
sc.collection.objects.link(o)
link(o, bump(mat("drape", (.2, .2, .24), .9), 300, .6, .002))

# ---- 灯光 ----
w = bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (.02, .022, .03, 1)


def area(loc, target, size, power, color):
    l = bpy.data.lights.new("a", "AREA")
    l.size, l.energy, l.color = size, power, color
    o = bpy.data.objects.new("a", l)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = False


area((.9, -.8, 2.5), (.1, 1.8, .9), 1.6, 30, (1, .82, .66))      # 正面暖主光
area((-1.6, .5, 2.2), (0, 2, 1), 1.0, 24, (.45, .62, 1))        # 左侧冷光
area((0, 2.2, 3.1), (0, 2.5, 0), 1.2, 14, (.7, .58, 1))        # 顶部淡紫
area((1.9, 1.2, 1.8), (.3, 1.4, .9), .5, 9, (.65, .55, 1))      # 轮廓光

area((-1.1, 2.0, 1.22), (-1.0, .8, .75), .6, 4, (.5, .68, 1))   # 屏幕主光
area((1.1, 2.4, 1.9), (1.1, 2.9, 1.5), .5, 4, (1, .66, .38))     # 展示柜暖光
pl = bpy.data.lights.new("lamp", "POINT")
pl.energy, pl.color, pl.shadow_soft_size = 7, (1, .58, .28), .05
po = bpy.data.objects.new("lamp", pl)
sc.collection.objects.link(po)
po.location = (-1.52, 1.85, 1.02)

# ---- 相机与渲染 ----
cam = bpy.data.cameras.new("c")
cam.lens, cam.sensor_fit, cam.sensor_height = 29, "VERTICAL", 36
cam.dof.use_dof, cam.dof.focus_distance, cam.dof.aperture_fstop = True, 3.0, 2.0
co = bpy.data.objects.new("c", cam)
sc.collection.objects.link(co)
co.location = (.55, -1.7, 1.48)
co.rotation_euler = (Vector((-.14, 2.2, 1.24)) - co.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = co

sc.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
device = "CPU"
for t in ("OPTIX", "CUDA"):
    try:
        prefs.compute_device_type = t
        prefs.get_devices()
        if any(d.type == t for d in prefs.devices):
            for d in prefs.devices:
                d.use = d.type == t
            sc.cycles.device, device = "GPU", t
            break
    except TypeError:
        pass
sc.cycles.samples, sc.cycles.use_denoising = SAMPLES, True
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, PCT
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = .25
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT
if BLEND:
    bpy.ops.wm.save_as_mainfile(filepath=BLEND)
bpy.ops.render.render(write_still=True)
print("DEVICE", device)
