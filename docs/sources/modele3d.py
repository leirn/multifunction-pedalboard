"""Modèle 3D du pédalier (Blender 5.x / module bpy).

Usage :  python3 modele3d.py [dossier_sortie]
Produit  pedalier.blend  et deux rendus PNG (assemblé, intérieur sans façade).
Unités : millimètres. Repère façade : x = gauche → droite vu de face, y = arrière (0) → avant (200),
comme dans docs/boitier.md. En Blender : X = x, Y = 200 − y (l'arrière est vers +Y), Z vers le haut.
"""
import math, os, sys
import bpy, bmesh
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.abspath(sys.argv[-1]) if len(sys.argv) > 1 and os.path.isdir(sys.argv[-1]) else os.getcwd()

# ---------------------------------------------------------------- dimensions (mm)
W, D = 400.0, 200.0            # façade
T_FAC = 3.0                    # alu composite
WALL = 18.0                    # cadre bois
FEET = 4.0                     # patins
BOT = 5.0                      # fond contreplaqué
H_FRONT, H_BACK = 45.0, 55.0   # dessus de façade au-dessus du dessous de la caisse
Z0 = FEET + BOT                # dessus du fond
THETA = math.atan2(H_BACK - H_FRONT, D)
Z_FRONT_TOP = FEET + H_FRONT

FN_X = (40, 105)
ACT_X = (175, 240, 305, 370)
ROW_BACK, ROW_FRONT = 60, 155
LED_BEHIND = 18
OLED_C = (72.5, 43.0)
OLED_PCB = (71.0, 42.0)
OLED_HOLES = (67.0, 38.5)
WIN = (58.0, 30.0)
WIN_C = (OLED_C[0], OLED_C[1] + 2.0)
STATUS = ((57.5, 76.0), (87.5, 76.0))
BOARD = (20.0, 66.0, 132.0, 66.0)   # x, y, largeur, profondeur (plaque à pastilles)
PITCH = 2.54

SW = {  # nom : (x, y)
    "SW1": (175, ROW_FRONT), "SW2": (240, ROW_FRONT), "SW3": (305, ROW_FRONT), "SW4": (370, ROW_FRONT),
    "SW5": (175, ROW_BACK), "SW6": (240, ROW_BACK), "SW7": (305, ROW_BACK), "SW8": (370, ROW_BACK),
    "FN1": (40, ROW_FRONT), "FN2": (105, ROW_FRONT),
}
# Panneau arrière : position x vue de face (vue de l'arrière : 400 − x)
REAR = {"EXP1": 93, "EXP2": 67, "KATANA": 41, "USB": 120, "COM": 158}
REAR_Z = FEET + 25.0

def Y(y):            # coordonnée façade → Blender
    return D - y

# ---------------------------------------------------------------- scène
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 0.001
scene.unit_settings.length_unit = "MILLIMETERS"

def collection(name):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

C_BOX = collection("Boitier bois")
C_FAC = collection("Facade")
C_SW = collection("Footswitches et LEDs")
C_OLED = collection("Ecran OLED")
C_ELEC = collection("Electronique")
C_REAR = collection("Panneau arriere")

def link(obj, coll):
    for c in obj.users_collection:
        c.objects.unlink(obj)
    coll.objects.link(obj)
    return obj

# ---------------------------------------------------------------- matériaux
def mat(name, rgb, metal=0.0, rough=0.5, emit=None, strength=0.0, alpha=1.0, transmission=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rough
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1)
        p.inputs["Emission Strength"].default_value = strength
    if transmission:
        p.inputs["Transmission Weight"].default_value = transmission
    if alpha < 1:
        p.inputs["Alpha"].default_value = alpha
    return m

def wood_mat():
    m = bpy.data.materials.new("Bois")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Roughness"].default_value = 0.6
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.002, 0.01, 0.06)
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.bands_direction = "Z"
    wave.inputs["Scale"].default_value = 3.0
    wave.inputs["Distortion"].default_value = 4.0
    wave.inputs["Detail"].default_value = 4.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.42, 0.25, 0.12, 1)
    ramp.color_ramp.elements[1].color = (0.70, 0.48, 0.27, 1)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], wave.inputs["Vector"])
    nt.links.new(wave.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], p.inputs["Base Color"])
    return m

M_WOOD = wood_mat()
M_PLY = mat("Contreplaque", (0.62, 0.48, 0.30), rough=0.8)
M_ALU = mat("Alu brosse", (0.80, 0.81, 0.83), metal=1.0, rough=0.32)
M_CHROME = mat("Chrome", (0.9, 0.9, 0.92), metal=1.0, rough=0.12)
M_STEEL = mat("Acier", (0.55, 0.55, 0.57), metal=1.0, rough=0.35)
M_BLACK = mat("Plastique noir", (0.02, 0.02, 0.02), rough=0.45)
M_RUBBER = mat("Caoutchouc", (0.03, 0.03, 0.03), rough=0.9)
M_FR4 = mat("Plaque a pastilles", (0.55, 0.36, 0.16), rough=0.6)
M_PCB = mat("PCB noir", (0.03, 0.05, 0.04), rough=0.4)
M_PCB_BLUE = mat("PCB bleu OLED", (0.02, 0.10, 0.35), rough=0.4)
M_TIN = mat("Etain", (0.75, 0.75, 0.72), metal=1.0, rough=0.3)
M_WHITE = mat("Plastique blanc", (0.85, 0.85, 0.82), rough=0.5)
M_PLEXI = mat("Plexi", (0.95, 0.95, 0.95), rough=0.02, transmission=1.0)
M_CAP = mat("Condensateur", (0.05, 0.08, 0.30), rough=0.4)

def led_mat(name, rgb, strength):
    return mat(name, tuple(0.35 + 0.65 * c for c in rgb), rough=0.15, emit=rgb, strength=strength)

# ---------------------------------------------------------------- primitives
def box(name, x0, y0, z0, x1, y1, z1, material, coll):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    o = bpy.context.object
    o.name = name
    o.scale = (abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(material)
    return link(o, coll)

def cyl(name, x, y, z0, z1, d, material, coll, verts=48, axis="Z"):
    h = z1 - z0
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=d / 2, depth=abs(h))
    o = bpy.context.object
    o.name = name
    if axis == "Z":
        o.location = (x, y, (z0 + z1) / 2)
    elif axis == "Y":     # x, z = centre ; z0..z1 = étendue en Y
        o.rotation_euler = (math.pi / 2, 0, 0)
        o.location = (x, (z0 + z1) / 2, y)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    return link(o, coll)

def dome(name, x, y, z, d, material, coll, height=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=d / 2, location=(x, y, z))
    o = bpy.context.object
    o.name = name
    o.scale = (1, 1, (height or d / 2) / (d / 2))
    bpy.ops.object.transform_apply(scale=True)
    # garder l'hémisphère supérieur
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context="VERTS")
    bm.to_mesh(o.data); bm.free()
    o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    return link(o, coll)

def prism(name, pts_yz, x0, x1, material, coll):
    """Prisme extrudé en X à partir d'un profil (Y, Z)."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    a = [bm.verts.new((x0, y, z)) for y, z in pts_yz]
    b = [bm.verts.new((x1, y, z)) for y, z in pts_yz]
    n = len(pts_yz)
    bm.faces.new(a[::-1]); bm.faces.new(b)
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.normal_update()
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me)
    coll.objects.link(o)
    o.data.materials.append(material)
    return o

def cut(target, cutters):
    for c in cutters:
        md = target.modifiers.new("cut", "BOOLEAN")
        md.operation = "DIFFERENCE"
        md.solver = "EXACT"
        md.object = c
        bpy.context.view_layer.objects.active = target
        bpy.ops.object.modifier_apply(modifier=md.name)
        bpy.data.objects.remove(c, do_unlink=True)

def underside(yb):   # Z du dessous de la façade à la coordonnée Blender Y
    return Z_FRONT_TOP + yb * math.tan(THETA) - T_FAC / math.cos(THETA)

# ---------------------------------------------------------------- boîtier bois
box("Fond", 0, 0, FEET, W, D, Z0, M_PLY, C_BOX)
for i, (fx, fy) in enumerate(((25, 25), (W - 25, 25), (25, D - 25), (W - 25, D - 25))):
    cyl(f"Patin {i+1}", fx, fy, 0, FEET, 18, M_RUBBER, C_BOX)
box("Paroi avant", WALL, 0, Z0, W - WALL, WALL, underside(WALL), M_WOOD, C_BOX)
back = box("Paroi arriere", WALL, D - WALL, Z0, W - WALL, D, underside(D - WALL), M_WOOD, C_BOX)
for name, x0 in (("Cote gauche", 0), ("Cote droit", W - WALL)):
    prism(name, [(0, Z0), (D, Z0), (D, underside(D)), (0, underside(0))], x0, x0 + WALL, M_WOOD, C_BOX)
yt = Y(98)
box("Traverse", 158, yt - 10, Z0, W - WALL, yt + 10, underside(yt + 10), M_WOOD, C_BOX)

# perçages panneau arrière
cutters = []
for name, x in REAR.items():
    if name in ("USB", "COM"):
        cutters.append(box("c", x - 6, D - WALL - 1, REAR_Z - 3.5, x + 6, D + 1, REAR_Z + 3.5, M_BLACK, C_BOX))
    else:
        cutters.append(cyl("c", x, REAR_Z, D - WALL - 1, D + 1, 11, M_BLACK, C_BOX, axis="Y"))
cut(back, cutters)

# ---------------------------------------------------------------- façade (repère local : Z = 0 dessus)
fac_objs = []
def F(o):
    fac_objs.append(o); return o

facade = F(box("Facade alu", 0, 0, -T_FAC, W, D, 0, M_ALU, C_FAC))
cutters = []
for name, (x, y) in SW.items():
    cutters.append(cyl("c", x, Y(y), -5, 2, 12, M_BLACK, C_FAC))
    cutters.append(cyl("c", x, Y(y - LED_BEHIND), -5, 2, 6, M_BLACK, C_FAC))
for x, y in STATUS:
    cutters.append(cyl("c", x, Y(y), -5, 2, 6, M_BLACK, C_FAC))
cutters.append(box("c", WIN_C[0] - WIN[0] / 2, Y(WIN_C[1]) - WIN[1] / 2, -5, WIN_C[0] + WIN[0] / 2, Y(WIN_C[1]) + WIN[1] / 2, 2, M_BLACK, C_FAC))
for sx in (-1, 1):
    for sy in (-1, 1):
        cutters.append(cyl("c", OLED_C[0] + sx * OLED_HOLES[0] / 2, Y(OLED_C[1]) + sy * OLED_HOLES[1] / 2, -5, 2, 2.5, M_BLACK, C_FAC, verts=16))
cut(facade, cutters)
bpy.ops.object.shade_flat()

# vis fraisées de façade
for i, (vx, vy) in enumerate(((9, 9), (W / 2, 9), (W - 9, 9), (9, D - 9), (W / 2, D - 9), (W - 9, D - 9), (9, D / 2), (W - 9, D / 2))):
    F(cyl(f"Vis facade {i+1}", vx, vy, 0, 0.3, 7, M_STEEL, C_FAC, verts=24))

# ---------------------------------------------------------------- footswitches
M_LED_BLUE_ON = led_mat("LED bleu vif", (0.16, 0.67, 0.97), 25)
M_LED_BLUE_DIM = led_mat("LED bleu faible", (0.05, 0.45, 1.0), 2.5)
M_LED_WHITE = led_mat("LED blanc faible", (1, 1, 1), 1.2)
M_LED_GREEN = led_mat("LED verte", (0.0, 0.99, 0.25), 12)
M_LED_BT = led_mat("LED bleue", (0.1, 0.3, 1.0), 12)
LED_STATE = {"SW1": M_LED_BLUE_ON, "FN1": M_LED_WHITE, "FN2": M_LED_WHITE}

def footswitch(name, x, y):
    yb = Y(y)
    F(cyl(f"{name} ecrou", x, yb, 0, 3, 17.5, M_CHROME, C_SW, verts=6))
    F(cyl(f"{name} rondelle", x, yb, 0, 0.6, 19, M_CHROME, C_SW))
    F(cyl(f"{name} fut filete", x, yb, 3, 10, 12, M_STEEL, C_SW))
    F(cyl(f"{name} poussoir", x, yb, 10, 16, 10.5, M_CHROME, C_SW))
    F(dome(f"{name} bouton", x, yb, 16, 10.5, M_CHROME, C_SW, height=3.5))
    F(cyl(f"{name} ecrou interieur", x, yb, -T_FAC - 3, -T_FAC, 17.5, M_CHROME, C_SW, verts=6))
    F(box(f"{name} corps", x - 10, yb - 13.5, -T_FAC - 32, x + 10, yb + 13.5, -T_FAC - 3, M_BLACK, C_SW))
    for dx in (-4, 4):
        F(box(f"{name} cosse", x + dx - 1.5, yb - 0.3, -T_FAC - 39, x + dx + 1.5, yb + 0.3, -T_FAC - 32, M_TIN, C_SW))

def led(name, x, y, material):
    yb = Y(y)
    F(cyl(f"{name} clip", x, yb, 0, 1.5, 8, M_BLACK, C_SW))
    F(cyl(f"{name} clip interieur", x, yb, -T_FAC - 4, -T_FAC, 7, M_BLACK, C_SW))
    F(cyl(f"{name} LED", x, yb, -T_FAC - 4, 3, 5, material, C_SW, verts=24))
    F(dome(f"{name} LED dome", x, yb, 3, 5, material, C_SW))
    F(box(f"{name} pattes", x - 1.5, yb - 0.3, -T_FAC - 10, x + 1.5, yb + 0.3, -T_FAC - 4, M_TIN, C_SW))

for name, (x, y) in SW.items():
    footswitch(name, x, y)
    led(f"LED {name}", x, y - LED_BEHIND, LED_STATE.get(name, M_LED_BLUE_DIM))
led("Temoin USB", *STATUS[0], M_LED_GREEN)
led("Temoin BT", *STATUS[1], M_LED_BT)

# ---------------------------------------------------------------- écran OLED (sous la façade)
img_path = os.path.join(OUT, "oled.png")
im = Image.new("RGB", (1024, 512), (0, 0, 0))
dr = ImageDraw.Draw(im)
def font(sz, bold=True):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, sz)
    return ImageFont.load_default()
WHT = (235, 245, 255)
dr.text((24, 14), "RIGS 1", font=font(52), fill=WHT)
dr.text((760, 14), "USB  BT", font=font(46), fill=WHT)
dr.line((16, 84, 1008, 84), fill=WHT, width=4)
dr.text((40, 108), "METAL", font=font(150), fill=WHT)
for i in range(8):
    cx = 640 + (i % 4) * 92
    cy = 120 if i >= 4 else 250
    dr.rectangle((cx, cy, cx + 76, cy + 100), outline=WHT, width=5, fill=WHT if i == 0 else None)
dr.text((24, 440), "PC0  canal 1", font=font(40), fill=WHT)
im.save(img_path)

oc = (OLED_C[0], Y(OLED_C[1]))
z_pcb_top = -T_FAC - 2 - 1.6 - 1.2
F(box("Plexi 2 mm", WIN_C[0] - 33, Y(WIN_C[1]) - 19, -T_FAC - 2, WIN_C[0] + 33, Y(WIN_C[1]) + 19, -T_FAC, M_PLEXI, C_OLED))
F(box("OLED verre", oc[0] - 31.5, oc[1] - 20 - 2, z_pcb_top, oc[0] + 31.5, oc[1] + 20 - 2, -T_FAC - 2.3, M_BLACK, C_OLED))
F(box("OLED PCB", oc[0] - OLED_PCB[0] / 2, oc[1] - OLED_PCB[1] / 2, z_pcb_top - 1.6, oc[0] + OLED_PCB[0] / 2, oc[1] + OLED_PCB[1] / 2, z_pcb_top, M_PCB_BLUE, C_OLED))
F(box("OLED connecteur", oc[0] + 30, oc[1] - 8, z_pcb_top - 10, oc[0] + 33, oc[1] + 8, z_pcb_top - 1.6, M_BLACK, C_OLED))
for sx in (-1, 1):
    for sy in (-1, 1):
        hx, hy = oc[0] + sx * OLED_HOLES[0] / 2, oc[1] + sy * OLED_HOLES[1] / 2
        F(cyl("OLED entretoise", hx, hy, z_pcb_top, -T_FAC, 4.5, M_TIN, C_OLED, verts=6))
        F(cyl("OLED vis", hx, hy, 0, 1.2, 4, M_STEEL, C_OLED, verts=16))
# zone active texturée
bpy.ops.mesh.primitive_plane_add(size=1, location=(WIN_C[0], Y(WIN_C[1]), -T_FAC - 2.15))
scr = bpy.context.object
scr.name = "OLED affichage"
scr.scale = (55.0, 27.5, 1)
bpy.ops.object.transform_apply(scale=True)
m = bpy.data.materials.new("Affichage OLED")
m.use_nodes = True
nt = m.node_tree
p = nt.nodes["Principled BSDF"]
p.inputs["Base Color"].default_value = (0, 0, 0, 1)
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = bpy.data.images.load(img_path)
tex.image.pack()
nt.links.new(tex.outputs["Color"], p.inputs["Emission Color"])
p.inputs["Emission Strength"].default_value = 6.0
scr.data.materials.append(m)
F(link(scr, C_OLED))

# placement de toute la façade : pivot au bord avant, inclinée
pivot = bpy.data.objects.new("Facade (pivot)", None)
C_FAC.objects.link(pivot)
for o in fac_objs:
    o.parent = pivot
pivot.location = (0, 0, Z_FRONT_TOP)
pivot.rotation_euler = (THETA, 0, 0)

# ---------------------------------------------------------------- électronique (sur le fond)
bx, by, bw, bd = BOARD
z_b = Z0 + 10
box("Plaque a pastilles 132x66", bx, Y(by + bd), z_b, bx + bw, Y(by), z_b + 1.6, M_FR4, C_ELEC)
for sx in (bx + 3, bx + bw - 3):
    for sy in (by + 3, by + bd - 3):
        cyl("Entretoise plaque", sx, Y(sy), Z0, z_b, 5, M_TIN, C_ELEC, verts=6)
zt = z_b + 1.6

def at(col, row):   # pastille (col, row) → coordonnées Blender
    return bx + 1.3 + col * PITCH, Y(by + 1.3 + row * PITCH)

# DevKit tourné d'un quart de tour : barrettes en colonnes 42 et 51, rangées 3…24, USB vers l'arrière (+Y)
xl, _ = at(42, 0); xr, _ = at(51, 0)
_, yf = at(0, 24); _, yr = at(0, 3)
for xx in (xl, xr):
    box("Barrette femelle 22", xx - 1.27, yf - 1.27, zt, xx + 1.27, yr + 1.27, zt + 8.5, M_BLACK, C_ELEC)
kxc = (xl + xr) / 2
kyc = (yf + yr) / 2 + 2.0
zk = zt + 8.5 + 2.5
ky0, ky1 = kyc - 31.5, kyc + 31.5          # ky1 = bout USB (arrière)
box("ESP32-S3-DevKitC-1", kxc - 12.75, ky0, zk, kxc + 12.75, ky1, zk + 1.6, M_PCB, C_ELEC)
box("Module WROOM", kxc - 9, ky0 + 1, zk + 1.6, kxc + 9, ky0 + 26, zk + 2.4, M_PCB, C_ELEC)
box("Blindage WROOM", kxc - 8, ky0 + 7.5, zk + 2.4, kxc + 8, ky0 + 24, zk + 5.2, M_STEEL, C_ELEC)
usb_ports = {}
for name, dx in (("USB", -6), ("COM", 6)):
    box(f"USB-C carte {name}", kxc + dx - 4.5, ky1 - 7, zk + 1.6, kxc + dx + 4.5, ky1 + 1, zk + 4.8, M_STEEL, C_ELEC)
    usb_ports[name] = Vector((kxc + dx, ky1 + 1, zk + 3.2))

def part_at(name, col, row, w, h, ht, material, cyl_d=None):
    x0, y0 = at(col, row); x1, y1 = at(col + w - 1, row + h - 1)
    return box(name, x0 - 1.1, y1 - 1.1, zt, x1 + 1.1, y0 + 1.1, zt + ht, material, C_ELEC)

emb = {}
for col, row, name in ((19, 10.5, "LEDS"), (27, 19, "SW A"), (33, 19, "SW B"), (34, 3, "OLED")):
    o = part_at(f"Embase {name}", col, row, 3, 2, 9, M_BLACK)
    x, yy = at(col + 1, row + 0.5)
    emb[name] = Vector((x, yy, zt + 9))
for col, name in ((8, "KATANA"), (18, "EXP2"), (28, "EXP1")):
    part_at(f"Connecteur {name}", col - 1.5, 0, 4, 1, 6, M_WHITE)
for c in (3, 9):
    part_at("PC817", c, 3, 2, 4, 3.5, M_BLACK)
    part_at("Resistance 1k", c + 2.4, 3, 1, 4, 2.5, M_WHITE)
for r in (3, 6):
    part_at("Resistance 1k", 17, r, 4, 1, 2.5, M_WHITE)
    part_at("Condensateur 100nF", 22, r, 1, 2, 5, M_CAP)
    part_at("Resistance 100k", 24, r, 4, 1, 2.5, M_WHITE)
part_at("1N5817", 3, 11, 5, 1, 2.5, M_BLACK)
part_at("Resistance 330", 12, 11, 5, 1, 2.5, M_WHITE)
x, yy = at(9.5, 11)
cyl("Condensateur 470uF", x, yy, zt, zt + 12, 8, M_CAP, C_ELEC)

# câbles (simplifiés)
def cable(name, pts, width=7.6, round_d=None, material=None):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    if round_d:
        cu.bevel_depth = round_d / 2
        cu.bevel_resolution = 3
    else:
        cu.extrude = width / 2
        cu.twist_mode = "Z_UP"
    o = bpy.data.objects.new(name, cu)
    C_ELEC.objects.link(o)
    o.data.materials.append(material or mat(name, (0.55, 0.55, 0.6), rough=0.6))
    return o

def under_fac(x, y, dz=-6):
    yb = Y(y)
    return Vector((x, yb, Z_FRONT_TOP + yb * math.tan(THETA) - T_FAC + dz))

up = Vector((0, 0, 6))
cable("Nappe LEDs", [emb["LEDS"], emb["LEDS"] + Vector((0, 4, 10)), under_fac(57.5, 76, -12)])
cable("Nappe switches A", [emb["SW A"], emb["SW A"] + Vector((10, -12, 6)), under_fac(150, 150, -40), under_fac(175, 142, -40)])
cable("Nappe switches B", [emb["SW B"], emb["SW B"] + Vector((14, -14, 8)), under_fac(200, 135, -42), under_fac(240, 110, -42), under_fac(305, 78, -40)])
cable("Nappe OLED", [emb["OLED"], emb["OLED"] + Vector((0, 10, 8)), under_fac(103, 43, -12)], material=M_WHITE)
for name in ("USB", "COM"):
    p0 = usb_ports[name]
    p3 = Vector((REAR[name], D - WALL - 12, REAR_Z))
    cable(f"Rallonge {name}", [p0, p0 + Vector((0, 14, 0)), p3 - Vector((0, 10, 0)), p3], round_d=4.5, material=M_BLACK)
for name in ("KATANA", "EXP2", "EXP1"):
    col = {"KATANA": 8, "EXP2": 18, "EXP1": 28}[name]
    x, yy = at(col, 0)
    cable(f"Cable {name}", [Vector((x, yy, zt + 6)), Vector((REAR[name], D - WALL - 28, REAR_Z))], round_d=3, material=M_WHITE)

# ---------------------------------------------------------------- panneau arrière
for name, x in REAR.items():
    if name in ("USB", "COM"):
        box(f"{name} embase USB-C (bride)", x - 11, D, REAR_Z - 7, x + 11, D + 2.5, REAR_Z + 7, M_BLACK, C_REAR)
        box(f"{name} prise USB-C", x - 4.5, D + 2.4, REAR_Z - 1.7, x + 4.5, D + 2.6, REAR_Z + 1.7, M_STEEL, C_REAR)
        box(f"{name} corps", x - 5, D - WALL - 12, REAR_Z - 3, x + 5, D - WALL, REAR_Z + 3, M_BLACK, C_REAR)
    else:
        cyl(f"{name} ecrou", x, REAR_Z, D, D + 2.5, 15, M_CHROME, C_REAR, verts=6, axis="Y")
        cyl(f"{name} collerette", x, REAR_Z, D + 2.5, D + 4, 12, M_STEEL, C_REAR, axis="Y")
        box(f"{name} corps jack", x - 8, D - WALL - 28, REAR_Z - 9, x + 8, D - WALL, REAR_Z + 9, M_BLACK, C_REAR)

# étiquettes (texte gravé) panneau arrière
for name, x in REAR.items():
    bpy.ops.object.text_add(location=(x, D + 0.2, REAR_Z + 13), rotation=(math.pi / 2, 0, math.pi))
    t = bpy.context.object
    t.data.body = name
    t.data.size = 5
    t.data.align_x = "CENTER"
    t.data.materials.append(M_WHITE)
    link(t, C_REAR)

# ---------------------------------------------------------------- lumière, caméra, rendu
world = bpy.data.worlds.new("Monde")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.75, 0.78, 0.82, 1)
bg.inputs["Strength"].default_value = 0.35
scene.world = world

def light(name, kind, loc, energy, size=None, rot=(0, 0, 0)):
    ld = bpy.data.lights.new(name, kind)
    ld.energy = energy
    if size and kind == "AREA":
        ld.size = size
    o = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    return o

key = light("Cle", "AREA", (550, -350, 600), 2.5e6, size=400)
key.rotation_euler = (Vector((200, 100, 30)) - key.location).to_track_quat("-Z", "Y").to_euler()
fill = light("Contre", "AREA", (-300, 500, 400), 8e5, size=500)
fill.rotation_euler = (Vector((200, 100, 30)) - fill.location).to_track_quat("-Z", "Y").to_euler()

# sol
box("Sol", -2000, -2000, -2, 2000, 2000, 0, mat("Sol", (0.18, 0.18, 0.19), rough=0.7), scene.collection)

cam_d = bpy.data.cameras.new("Camera")
cam_d.lens = 50
cam_d.clip_start = 10; cam_d.clip_end = 20000
cam = bpy.data.objects.new("Camera", cam_d)
scene.collection.objects.link(cam)
scene.camera = cam

def aim(loc, target, lens=50):
    cam.location = loc
    cam.data.lens = lens
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()

scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = int(os.environ.get("SAMPLES", 48))
scene.cycles.use_denoising = True
scene.render.resolution_x, scene.render.resolution_y = 1600, 1000
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "AgX"

aim((560, -420, 420), (205, 95, 25))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "pedalier.blend"), compress=True)

if os.environ.get("RENDER", "1") == "1":
    scene.render.filepath = os.path.join(OUT, "rendu-assemble.png")
    bpy.ops.render.render(write_still=True)
    # intérieur : façade masquée
    for o in fac_objs + [pivot]:
        if o.users_collection and o.users_collection[0] == C_FAC:
            o.hide_render = True
    aim((150, -150, 380), (120, 120, 20), lens=35)
    scene.render.filepath = os.path.join(OUT, "rendu-interieur.png")
    bpy.ops.render.render(write_still=True)
    # arrière
    for o in fac_objs:
        o.hide_render = False
    aim((-180, 560, 230), (150, 150, 30), lens=50)
    scene.render.filepath = os.path.join(OUT, "rendu-arriere.png")
    bpy.ops.render.render(write_still=True)
print("ok")
