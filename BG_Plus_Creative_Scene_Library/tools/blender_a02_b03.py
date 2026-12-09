"""BG-A02 + BG-B03 曜石黑高级科技: 复用 blender_a02.py 的建模与机位，只替换材质和灯光。
用法同 blender_a02.py。"""
from pathlib import Path

STYLE = r'''
# ---- B03 曜石黑 + 智慧银 ----
def tune(name, color=None, rough=None, metal=None, emit=None, power=None):
    m = bpy.data.materials[name]
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    if rough is not None:
        b.inputs["Roughness"].default_value = rough
    if metal is not None:
        b.inputs["Metallic"].default_value = metal
    if color:
        b.inputs["Base Color"].default_value = (*color, 1)
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
    if power is not None:
        b.inputs["Emission Strength"].default_value = power


def ramp(name, c1, c2, rough=None, pos=None):
    nt = bpy.data.materials[name].node_tree
    for n in nt.nodes:
        if n.type == "VALTORGB":
            n.color_ramp.elements[0].color, n.color_ramp.elements[1].color = (*c1, 1), (*c2, 1)
            if pos:
                n.color_ramp.elements[0].position, n.color_ramp.elements[1].position = pos
    if rough is not None:
        nt.nodes["Principled BSDF"].inputs["Roughness"].default_value = rough


ramp("wall", (.009, .009, .011), (.016, .016, .019), .55)
ramp("slab", (.006, .006, .007), (.16, .15, .14), .08, (.56, .74))      # 黑色岩板, 浅纹
ramp("rug", (.012, .012, .014), (.04, .04, .045))
tune("white", (.022, .022, .026), .28, .35)                             # 柜体与桌腿改曜石黑
tune("metal", (.72, .73, .76), .18, 1)
tune("ceramic", (.5, .5, .52), .2, .9)
tune("drape", (.018, .018, .022))
tune("lav", (.7, .72, .78), emit=(.72, .76, .88), power=3.2)            # 灯带改智慧银
tune("cyan", (.6, .65, .72), emit=(.62, .7, .84), power=2.4)
tune("teal", emit=(.55, .62, .74), power=1.4)
tune("ui", emit=(.2, .27, .42), power=1.6)
tune("dim", (.003, .004, .006), emit=(.003, .005, .009))
tune("warm", emit=(1, .56, .24), power=7)
for m in ("wood", "wood2"):                                             # 深色木地板
    br = next(n for n in bpy.data.materials[m].node_tree.nodes if n.type == "TEX_BRICK")
    br.inputs["Color1"].default_value = (.022, .015, .011, 1)
    br.inputs["Color2"].default_value = (.013, .009, .007, 1)
    br.inputs["Mortar"].default_value = (.002, .002, .002, 1)
    bpy.data.materials[m].node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .18
for o in [o for o in sc.collection.objects if o.type == "LIGHT"]:       # 冷紫光改为中性银光
    r, g, b_ = o.data.color
    if b_ > r:
        o.data.color = (.82, .87, 1)
area((1.5, 2.1, 2.3), (.3, 1.4, 1.0), .35, 22, (.85, .9, 1))             # 椅背轮廓光
area((-.9, 1.9, 2.4), (.3, 1.4, .8), .35, 14, (.9, .92, 1))
area((1.0, .1, 1.7), (1.2, 2.7, 1.2), .8, 7, (1, .86, .7))               # 柜体层次
sc.view_settings.exposure = .65

'''

src = (Path(__file__).parent / "blender_a02.py").read_text(encoding="utf-8")
mark = "sc.render.engine = \"CYCLES\""
assert src.count(mark) == 1
exec(compile(src.replace(mark, STYLE + mark), "blender_a02_b03", "exec"))
