"""Shared helpers for Alonar sprite models: primitives, the chibi body parts and the 40x40 pixel-art renderer.
Loaded by enemies.py and beasts.py with exec(); they set OUT and ONLY first."""
import bpy, math, sys, os
import numpy as np
from mathutils import Vector, Matrix


def hexc(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
_mats = {}
# Palette regions (heroes): a material named by a region key ('tunic', 'hair3', ...) renders in a flat key colour,
# and the post-process paints it with the game's palette ramp so the in-game recolouring keeps working.
REG = {}             # region name -> key colour used in the flat pass
PALETTE_REGIONS = {} # key colour -> list of ramp colours (indexed by light band) or [one fixed colour]
def M(h):
    if h not in _mats:
        c = hexc(REG.get(h, h))
        if h in REG: c = tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)   # keys must come out exact in sRGB
        m = bpy.data.materials.new(h); m.diffuse_color = (*c, 1); _mats[h] = m
    return _mats[h]

root = None
HEADPART = [0]   # >0 while a head part (face, hair, helmet, hat...) is being built: tallify shrinks those
def headpart(fn):
    def w(*a, **k):
        HEADPART[0] += 1
        try: return fn(*a, **k)
        finally: HEADPART[0] -= 1
    return w
def _add(o, col):
    o.data.materials.append(M(col)); o.parent = root
    if HEADPART[0]: o['head'] = 1
    for p in o.data.polygons: p.use_smooth = True
    return o
def sphere(loc, r, col, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12); o = bpy.context.object; o.scale = scale; return _add(o, col)
def box(loc, size, col, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size; return _add(o, col)
def cone(p0, p1, r0, r1, col, flat=1.0):
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0
    bpy.ops.mesh.primitive_cone_add(radius1=r0, radius2=r1, depth=d.length, location=tuple((p0 + p1) / 2), vertices=16)
    o = bpy.context.object; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    o.scale = (1, flat, 1); return _add(o, col)
def cyl(p0, p1, r, col): return cone(p0, p1, r, r, col)
def disc(loc, r, depth, col, axis='y'):
    rot = (math.radians(90), 0, 0) if axis == 'y' else (0, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=20); return _add(bpy.context.object, col)

# ---------- the chibi body: model faces -Y (the camera), feet at z=0, head centre z=2.3 ----------
HEAD_Z, HEAD_R = 2.28, 0.82   # anime chibi: a slightly bigger head
RH = (-0.64, -0.16, 0.82)   # right hand (screen-left when facing the camera)
LH = (0.64, -0.16, 0.82)

# ---------- anime face: big tall eyes with a lash line, two highlights, tiny mouth, blush ----------
LASH = '#1a1424'
def anime_eyes(eyes, glow=False, white='#ffffff', angry=False):
    z = HEAD_Z - 0.16
    for s in (-1, 1):
        x = 0.3 * s
        if glow:
            sphere((x, -0.72, z), 0.15, eyes, (1, 0.45, 1.25)); sphere((x - 0.04 * s, -0.79, z + 0.06), 0.045, white)
            box((x, -0.74, z + 0.2), (0.32, 0.06, 0.06), LASH, (0, -0.3 * s if angry else 0.2 * s, 0))
            continue
        box((x, -0.73, z), (0.27, 0.06, 0.38), white)                                     # eye white
        box((x - 0.015 * s, -0.765, z - 0.03), (0.21, 0.06, 0.32), eyes)                  # iris
        box((x - 0.015 * s, -0.785, z + 0.07), (0.21, 0.05, 0.12), LASH)                  # dark top of the iris
        box((x + 0.05 * s, -0.81, z + 0.05), (0.08, 0.04, 0.1), white)                    # big highlight
        box((x - 0.06 * s, -0.81, z - 0.11), (0.045, 0.04, 0.045), white)                 # small highlight
        box((x, -0.755, z + 0.21), (0.33, 0.07, 0.07), LASH, (0, (-0.3 if angry else 0.18) * s, 0))   # upper lash line
        box((x + 0.17 * s, -0.75, z + 0.17), (0.08, 0.06, 0.05), LASH, (0, 0.6 * s, 0))  # lash wing
def anime_mouth(col='#8a3a3a', blush='#f4a0a0'):
    box((0, -0.78, HEAD_Z - 0.48), (0.1, 0.04, 0.035), col)
    if blush:
        for s in (-1, 1): box((0.46 * s, -0.66, HEAD_Z - 0.38), (0.16, 0.05, 0.06), blush)
def head(skin, eyes='#2a2024', glow=False):
    sphere((0, 0, HEAD_Z), HEAD_R, skin, (1, 0.95, 0.95))
    for s in (-1, 1): sphere((0.8 * s, 0.02, HEAD_Z - 0.1), 0.14, skin, (0.6, 1, 1.1))   # ears
    anime_eyes(eyes, glow, angry=True)
    for s in (-1, 1): box((0.3 * s, -0.74, HEAD_Z + 0.2), (0.24, 0.05, 0.05), '#3a2a24', (0, -0.3 * s, 0))   # angry brows
    anime_mouth('#6a2a20', None)
def skull(bone, eyes):
    sphere((0, 0, HEAD_Z + 0.02), HEAD_R, bone, (1, 0.95, 0.92))
    box((0, -0.1, HEAD_Z - 0.66), (0.8, 0.66, 0.3), bone)
    for x in (-0.28, 0.28): sphere((x, -0.56, HEAD_Z - 0.14), 0.28, '#2a2420', (1, 0.7, 1.05)); sphere((x, -0.72, HEAD_Z - 0.16), 0.08, eyes)
    box((0, -0.79, HEAD_Z - 0.38), (0.1, 0.06, 0.14), '#2a2420')
def anime_hair(col, col2=None, long=False, spiky=False, bangs=True, ahoge=True):
    col2 = col2 or col
    sphere((0, 0.12, HEAD_Z + 0.14), HEAD_R + 0.07, col, (1.03, 0.98, 0.95))
    if bangs:   # pointed strands over the forehead, alternating tones
        for i, x in enumerate((-0.52, -0.3, -0.1, 0.1, 0.3, 0.52)):
            cone((x * 1.05, -0.5, HEAD_Z + 0.66), (x * 1.18 + 0.04 * (i % 2), -0.79, HEAD_Z + 0.12 - 0.08 * (i % 2)), 0.16, 0.015, col if i % 2 else col2, flat=0.65)
    for s in (-1, 1):   # long side locks framing the face
        cone((0.66 * s, -0.25, HEAD_Z + 0.35), (0.74 * s, -0.4, HEAD_Z - 0.6), 0.17, 0.02, col, flat=0.7)
    if spiky:
        for x, y in ((-0.38, 0.1), (0.0, 0.3), (0.38, 0.1), (-0.2, -0.15), (0.22, -0.15)): cone((x, y, HEAD_Z + 0.55), (x * 1.6, y + 0.25, HEAD_Z + 1.02), 0.2, 0.02, col)
    if ahoge: cone((0.05, -0.1, HEAD_Z + 0.85), (0.3, -0.25, HEAD_Z + 1.12), 0.06, 0.01, col, flat=0.5)
    if long:
        box((0, 0.42, HEAD_Z - 0.6), (1.16, 0.32, 1.0), col)
        for x in (-0.4, -0.13, 0.13, 0.4): cone((x, 0.5, HEAD_Z - 0.95), (x, 0.56, HEAD_Z - 1.32), 0.15, 0.02, col2, flat=0.6)
def hair(col, bangs=True, long=False):
    anime_hair(col, None, long=long, bangs=bangs, ahoge=False)
def hood(col, inner='#1c1418'):
    sphere((0, 0.16, HEAD_Z + 0.06), HEAD_R + 0.12, col, (1.05, 1, 1.02))
    cone((0, 0.3, HEAD_Z + 0.6), (0, 0.55, HEAD_Z + 1.05), 0.4, 0.05, col)
    sphere((0, -0.5, HEAD_Z - 0.1), 0.52, inner, (1, 0.4, 1))          # shadow of the hood around the face
def helm(col, visor='#1a1a22', eyes=None, plume=None, horns=None):
    sphere((0, 0, HEAD_Z + 0.04), HEAD_R + 0.08, col, (1, 0.97, 0.98))
    box((0, -0.78, HEAD_Z - 0.08), (0.9, 0.08, 0.16), visor)
    if eyes: [sphere((x, -0.82, HEAD_Z - 0.08), 0.07, eyes) for x in (-0.24, 0.24)]
    box((0, -0.8, HEAD_Z - 0.4), (0.1, 0.06, 0.4), col)
    if plume: cone((0, 0.15, HEAD_Z + 0.7), (0, 0.65, HEAD_Z + 0.95), 0.16, 0.05, plume)
    if horns: horn(horns, 0.9)
def horn(col, size=1.0):
    for s in (-1, 1): cone((0.45 * s, 0, HEAD_Z + 0.45), (0.85 * s * size, 0.05, HEAD_Z + 0.95 * size), 0.15, 0.02, col)
def crown(col, gem='#e03a2a'):
    cyl((0, 0, HEAD_Z + 0.55), (0, 0, HEAD_Z + 0.78), 0.55, col)
    for a in range(0, 360, 45):
        x, y = 0.5 * math.cos(math.radians(a)), 0.5 * math.sin(math.radians(a))
        cone((x, y, HEAD_Z + 0.75), (x, y, HEAD_Z + 1.02), 0.09, 0.0, col)
    sphere((0, -0.55, HEAD_Z + 0.66), 0.08, gem)
def witch_hat(col, band='#c8a040'):
    disc((0, 0.05, HEAD_Z + 0.55), 0.95, 0.08, col, axis='z')
    cone((0, 0.05, HEAD_Z + 0.55), (0.18, 0.3, HEAD_Z + 1.12), 0.58, 0.04, col)
    cyl((0, 0.05, HEAD_Z + 0.6), (0, 0.05, HEAD_Z + 0.72), 0.6, band)
def flames(col, tip):
    for x, y, h in ((0, 0.05, 1.1), (-0.35, 0.1, 0.85), (0.35, 0.1, 0.85), (-0.15, 0.35, 0.9), (0.2, 0.3, 0.95)):
        cone((x, y, HEAD_Z + 0.45), (x * 1.2, y + 0.1, HEAD_Z + h), 0.26, 0.03, col)
    sphere((0, 0.05, HEAD_Z + 0.55), 0.35, tip)
def feathers(cols):
    for i, c in enumerate(cols): cone((-0.25 + 0.25 * i, 0.15, HEAD_Z + 0.6), (-0.35 + 0.35 * i, 0.25, HEAD_Z + 1.02), 0.1, 0.02, c, flat=0.4)
def beard(col): cone((0, -0.45, HEAD_Z - 0.4), (0, -0.55, HEAD_Z - 1.0), 0.42, 0.06, col)
def scarf(col): box((0, -0.62, HEAD_Z - 0.38), (0.9, 0.3, 0.28), col)

def arms(sleeve, hand, cuff=None):
    # oversized "balloon" sleeves gathered at the wrist
    for s in (-1, 1):
        sphere((0.52 * s, 0, 1.45), 0.19, sleeve)
        sphere((0.6 * s, -0.06, 1.12), 0.21, sleeve, (1, 1, 1.35))
        cyl((0.63 * s, -0.12, 0.95), (0.64 * s, -0.15, 0.88), 0.1, cuff or sleeve)
        sphere((0.64 * s, -0.16, 0.8), 0.12, hand)
def sneakers(x, body, sole='#f4f2f8', accent='#ff8ac0'):
    sphere((x, -0.12, 0.09), 0.17, body, (1, 1.45, 0.65))                       # chunky rounded shoe
    box((x, -0.12, 0.025), (0.3, 0.5, 0.05), sole)                                # thick white sole
    box((x + 0.14 * (1 if x > 0 else -1), -0.12, 0.1), (0.03, 0.3, 0.06), accent) # side stripe
def legs(pants, shoes):
    for x in (-0.18, 0.18):
        cyl((x, 0, 0.62), (x, 0, 0.12), 0.11, pants)                              # slim long legs
        sneakers(x, shoes)
def tunic(col, belt='#3a2a1c', buckle='#d8b040'):
    cone((0, 0, 0.56), (0, 0, 1.6), 0.6, 0.42, col)                              # oversized, flared hem
    cyl((0, 0, 0.78), (0, 0, 0.9), 0.52, belt); box((0, -0.5, 0.84), (0.16, 0.06, 0.14), buckle)
def robe(col, trim=None):
    # long coat to the knee with slim legs and shoes below
    cone((0, 0, 0.3), (0, 0, 1.6), 0.66, 0.42, col)
    if trim: cyl((0, 0, 0.3), (0, 0, 0.38), 0.67, trim)
    legs('#2e2a44', '#3a3450')
def armor(col, trim, under):
    cone((0, 0, 0.6), (0, 0, 1.62), 0.5, 0.48, col)
    box((0, -0.45, 1.15), (0.5, 0.12, 0.6), trim)                     # breastplate ridge
    for s in (-1, 1): sphere((0.56 * s, 0, 1.5), 0.28, trim, (1, 1, 0.8))   # pauldrons
    cyl((0, 0, 0.6), (0, 0, 0.72), 0.53, under)
def cape(col):
    box((0, 0.42, 0.95), (1.05, 0.1, 1.25), col, (math.radians(8), 0, 0))
def wings(col):
    for s in (-1, 1):
        cone((0.25 * s, 0.35, 1.4), (1.0 * s, 0.5, 2.15), 0.38, 0.03, col, flat=0.2)
        cone((0.25 * s, 0.35, 1.3), (0.9 * s, 0.5, 0.8), 0.26, 0.02, col, flat=0.2)

def sword(blade='#c8ccd6', hilt='#6a4a2a', long=1.0):
    x, y, z = RH
    box((x, y - 0.2, z - 0.04), (0.1, 0.1, 0.3), hilt); box((x, y - 0.2, z + 0.14), (0.42, 0.12, 0.1), hilt)
    box((x, y - 0.2, z + 0.2 + 0.5 * long), (0.2, 0.06, 1.0 * long), blade)
def dagger(blade='#c8ccd6', hilt='#4a3020'):
    x, y, z = RH
    box((x, y - 0.2, z), (0.08, 0.08, 0.2), hilt); box((x, y - 0.2, z + 0.32), (0.14, 0.05, 0.44), blade)
def axe(head='#b8bcc6', handle='#6a4a2a'):
    x, y, z = RH
    cyl((x, y - 0.2, z - 0.3), (x, y - 0.2, z + 1.2), 0.07, handle)
    box((x - 0.22, y - 0.2, z + 1.0), (0.42, 0.08, 0.5), head)
def mace(head='#9aa2b0', handle='#5a4a3a'):
    x, y, z = RH
    cyl((x, y - 0.2, z - 0.2), (x, y - 0.2, z + 0.8), 0.07, handle); sphere((x, y - 0.2, z + 0.95), 0.26, head)
    for a in (0, 90, 180, 270): cone((x, y - 0.2, z + 0.95), (x + 0.4 * math.cos(math.radians(a)), y - 0.2 + 0.4 * math.sin(math.radians(a)), z + 0.95), 0.08, 0, head)
def staff(orb, wood='#6a4a2a', top=None):
    x, y, z = RH
    cyl((x - 0.08, y - 0.2, 0.15), (x - 0.08, y - 0.2, 2.2), 0.07, wood)
    if top == 'skull': skullsmall((x - 0.08, y - 0.2, 2.3))
    else: sphere((x - 0.08, y - 0.2, 2.32), 0.2, orb)
    if top == 'claw':
        for a in (0, 120, 240): cone((x - 0.08, y - 0.2, 2.12), (x - 0.08 + 0.22 * math.cos(math.radians(a)), y - 0.2 + 0.22 * math.sin(math.radians(a)), 2.5), 0.05, 0.01, wood)
def skullsmall(loc):
    sphere(loc, 0.2, '#ece6d2'); [sphere((loc[0] + dx, loc[1] - 0.15, loc[2]), 0.05, '#2a2420') for dx in (-0.07, 0.07)]
def spear(tip='#d8dce6', shaft='#7a5a3a'):
    x, y, z = RH
    cyl((x - 0.05, y - 0.2, 0.1), (x - 0.05, y - 0.2, 2.15), 0.06, shaft); cone((x - 0.05, y - 0.2, 2.15), (x - 0.05, y - 0.2, 2.55), 0.14, 0.0, tip)
def scythe(blade='#b8b0c8', shaft='#3a2a3a'):
    x, y, z = RH
    cyl((x - 0.05, y - 0.2, 0.1), (x - 0.05, y - 0.2, 2.3), 0.06, shaft)
    cone((x - 0.05, y - 0.2, 2.25), (x + 0.7, y - 0.2, 1.9), 0.16, 0.01, blade, flat=0.3)
def shield(col, rim, boss=None):
    x, y, z = LH
    disc((x, y - 0.22, z + 0.2), 0.46, 0.12, rim); disc((x, y - 0.29, z + 0.2), 0.38, 0.06, col)
    if boss: sphere((x, y - 0.33, z + 0.2), 0.11, boss)

# ---------- render setup ----------
sc = bpy.context.scene
cam = bpy.data.cameras.new('cam'); cam.type = 'ORTHO'; cam.ortho_scale = 4.0
co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co)
tilt = math.radians(18); d = 20; cz = 1.6
co.rotation_euler = (math.radians(90) - tilt, 0, 0); co.location = (0, -d * math.cos(tilt), cz + d * math.sin(tilt)); sc.camera = co
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading
sh.show_cavity = False; sh.show_specular_highlight = False
sc.display.render_aa = 'OFF'; sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = 40; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'
OUTLINE = np.array(hexc('#2a2340'))   # navy line, like modern anime character sheets
SHADOW_TINT = np.array(hexc('#8886d6'))  # cel shadows lean cool (lavender-blue) instead of plain darker
# In the game 'back' is the sprite facing the camera (walking down the screen) and 'forward' walks away.
DIRS = (('back', 0), ('left', -90), ('right', 90), ('forward', 180))

def grab(path):
    im = bpy.data.images.load(path); w, h = im.size
    return np.array(im.pixels[:]).reshape(h, w, 4), im
def render_to(path): sc.render.filepath = path; bpy.ops.render.render(write_still=True)

RES = 40          # sprite size in px; heroes use 80 for more detail
BANDS4 = False    # 4 light bands (full 4-shade ramps) instead of 3
CEL = True        # anime look: two flat tones (lit / shadow) instead of soft bands
for _n in ('head', 'skull', 'anime_hair', 'hair', 'hood', 'helm', 'horn', 'crown', 'witch_hat', 'flames', 'feathers', 'beard', 'scarf'):
    if _n in globals(): globals()[_n] = headpart(globals()[_n])
TALL = False      # adult anime proportions: 80x120 sprites, long legs, a smaller head (see tallify)
def _tall_z(z):
    # chibi heights -> tall heights: legs x3.4, torso x1.85, head and above x0.6
    if z <= 0.62: return z * 3.4
    if z <= 1.55: return 2.108 + (z - 0.62) * 1.85
    return 3.93 + (z - 1.55) * 0.6   # a short neck: the head sits a little above the collar
def tallify(top):
    # Re-shapes a finished chibi figure into adult proportions. Objects that belong to the head
    # (centre above the neck and near the axis) also shrink sideways, so the head gets smaller;
    # held props (staves, orbs, swords) only follow the height mapping and stay in the hand.
    for o in [c for c in top.children_recursive if c.type == 'MESH']:
        mw = o.matrix_world.copy()
        pts = [mw @ v.co for v in o.data.vertices]
        cx = sum(p.x for p in pts) / len(pts); cz = sum(p.z for p in pts) / len(pts)
        head = bool(o.get('head')) or (cz >= 1.7 and abs(cx) < 0.6)
        for v, p in zip(o.data.vertices, pts):
            k = 0.58 if head else 1.0
            v.co = Vector((p.x * k, p.y * k, _tall_z(p.z)))
        o.parent = None; o.matrix_world = Matrix.Identity(4); o.parent = top; o.matrix_parent_inverse = Matrix.Identity(4)
def render_model(eid, build, prefix='en3d'):
    global root
    for o in list(bpy.data.objects):
        if o is not co: bpy.data.objects.remove(o)
    root = bpy.data.objects.new(eid, None); sc.collection.objects.link(root)
    build()
    if TALL: bpy.context.view_layer.update(); tallify(root)
    sc.render.resolution_x = RES; sc.render.resolution_y = RES * 3 // 2 if TALL else RES
    cam.ortho_scale = 6.0 if TALL else 4.0
    czz = 2.55 if TALL else 1.6
    co.location = (0, -d * math.cos(tilt), czz + d * math.sin(tilt))
    frames = []
    for name, rz in DIRS:
        root.rotation_euler = (0, 0, math.radians(rz))
        p = os.path.join(OUT, f'{prefix}_{eid}_{name}.png'); tmp = os.path.join(OUT, '_light.png')
        sh.light = 'FLAT'; sh.color_type = 'MATERIAL'; render_to(p)
        sh.light = 'STUDIO'; sh.color_type = 'SINGLE'; sh.single_color = (0.8, 0.8, 0.8); render_to(tmp)
        col, im = grab(p); lit, _ = grab(tmp)
        a = col[..., 3] > 0.5
        L = lit[..., :3].mean(-1)
        lv = np.where(L > 0.62, 1.0, np.where(L > 0.42, 0.82, 0.64))
        if BANDS4: lv = np.where(L > 0.7, 1.0, np.where(L > 0.55, 0.82, np.where(L > 0.4, 0.7, 0.6)))
        if CEL: lv = np.where(L > 0.52, 1.0, 0.7)   # anime cel shading: one hard shadow tone (band index; colour set below)
        rgb = np.clip(col[..., :3] * lv[..., None], 0, 1)
        if CEL: sm = lv < 1.0; rgb[sm] = col[..., :3][sm] * 0.84 * 0.76 + SHADOW_TINT * 0.24   # light lavender shadows, like the reference sheets
        band = np.where(lv == 1.0, 0, np.where(lv == 0.82, 1, np.where(lv == 0.6, 3, 2)))
        for key, ramp in PALETTE_REGIONS.items():
            m = a & (np.abs(col[..., :3] - np.array(hexc(key))).max(-1) < 0.03)
            if not m.any(): continue
            pal = np.array([hexc(c) for c in ramp])
            rgb[m] = pal[np.minimum(band[m], len(ramp) - 1)]
        ring = np.zeros_like(a)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)): ring |= np.roll(np.roll(a, dy, 0), dx, 1)
        ring &= ~a
        out = np.zeros_like(col); out[a, :3] = rgb[a]; out[a, 3] = 1; out[ring, :3] = OUTLINE; out[ring, 3] = 1
        im.pixels[:] = out.ravel(); im.filepath_raw = p; im.file_format = 'PNG'; im.save()
        frames.append(out)
        ys, xs = np.where(out[..., 3] > 0)
        if xs.min() == 0 or xs.max() == out.shape[1] - 1 or ys.min() == 0 or ys.max() == out.shape[0] - 1: print('CLIPPED', eid, name)
    os.remove(os.path.join(OUT, '_light.png'))
    return frames

def save_sheet(path, tiles, cols, k):
    rows = (len(tiles) + cols - 1) // cols
    TH = max(t.shape[0] for t in tiles); TW = max(t.shape[1] for t in tiles)
    sheet = np.zeros((rows * TH * k, cols * TW * k, 4))
    for i, t in enumerate(tiles):
        r, c = divmod(i, cols); big = t.repeat(k, 0).repeat(k, 1); h, w = big.shape[:2]
        y0 = (rows - 1 - r) * TH * k; x0 = c * TW * k
        sheet[y0:y0 + h, x0:x0 + w] = big
    bg = np.array([0.36, 0.55, 0.28, 1]); m = sheet[..., 3:4]; sheet = sheet * m + bg * (1 - m)
    pv = bpy.data.images.new('sheet', sheet.shape[1], sheet.shape[0], alpha=True); pv.pixels[:] = sheet.ravel()
    pv.filepath_raw = path; pv.file_format = 'PNG'; pv.save()
