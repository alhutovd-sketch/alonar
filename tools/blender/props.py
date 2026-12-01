"""World props and NPCs for Alonar: fir tree, cottage, inn, grave, ore and herb nodes, innkeeper and merchant.
80x80 sprites seen from the game camera (prop3d_<id>_back.png is the one the game uses).

Run headless:  blender -b --factory-startup -P props.py -- <out_dir> [id ...]
"""
import os, sys
ARGS = sys.argv[sys.argv.index('--') + 1:]
OUT = ARGS[0]
ONLY = set(ARGS[1:])
os.makedirs(OUT, exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib.py'), encoding='utf-8').read())
RES = 80
BANDS4 = True
DIRS = (('back', 0),)   # props are drawn from one side only

def torus(loc, R, r, col, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot); return _add(bpy.context.object, col)

# ---------- nature ----------
def tree():
    cyl((0, 0.1, 0), (0, 0.1, 0.75), 0.2, '#6a4428')
    for z, r, h, c in ((0.55, 1.3, 1.3, '#2e6a3a'), (1.35, 1.05, 1.15, '#378040'), (2.1, 0.78, 1.05, '#45994c'), (2.75, 0.48, 0.85, '#55ac58')):
        cone((0, 0.1, z), (0, 0.1, z + h), r, 0.02, c)
        torus((0, 0.1, z + 0.06), r * 0.92, 0.07, '#24542e')                        # dark rim of each tier
def ore():
    for (x, y, z, r, sc) in ((-0.55, 0.1, 0.35, 0.6, (1, 0.9, 0.75)), (0.45, 0.2, 0.3, 0.55, (1.1, 0.9, 0.7)), (0, -0.15, 0.55, 0.7, (1, 0.9, 0.85)), (0.1, 0.45, 0.25, 0.5, (1.2, 0.8, 0.6))):
        sphere((x, y, z), r, '#8a8a92', sc)
    for (x, y, z) in ((-0.15, -0.78, 0.65), (0.25, -0.72, 0.85), (-0.55, -0.48, 0.5), (0.6, -0.35, 0.4), (0.0, -0.75, 0.35)):
        box((x, y, z), (0.16, 0.08, 0.12), '#f0c040', (0.3, 0.5, 0.2))               # gold veins
    for (x, y, z) in ((-0.35, -0.6, 0.85), (0.4, -0.55, 0.6)): box((x, y, z), (0.1, 0.05, 0.08), '#9adcff', (0.5, 0.2, 0.7))   # crystals
    root.scale = (1.25, 1.25, 1.25)
def herb():
    for a in range(0, 360, 40):
        x, y = 0.55 * math.cos(math.radians(a)), 0.45 * math.sin(math.radians(a))
        cone((x * 0.3, y * 0.3, 0.05), (x, y, 0.75 + 0.2 * math.sin(a)), 0.16, 0.02, '#4aa848' if a % 80 else '#2e7a2a', flat=0.4)
    sphere((0, 0, 0.3), 0.45, '#3a8a38', (1.2, 1, 0.7))
    for (x, y, z) in ((-0.35, -0.4, 0.75), (0.3, -0.45, 0.85), (0, -0.55, 0.6), (0.45, -0.2, 1.0), (-0.5, -0.1, 1.0)):
        for a in range(0, 360, 72): sphere((x + 0.09 * math.cos(math.radians(a)), y - 0.03, z + 0.09 * math.sin(math.radians(a))), 0.07, '#ff8ad0')
        sphere((x, y - 0.06, z), 0.05, '#ffe060')
    root.scale = (1.45, 1.45, 1.45)
def grave():
    sphere((0, 0.15, 0.05), 0.85, '#6a5a3a', (1, 1.1, 0.3))                         # earth mound
    box((0, 0.3, 0.75), (0.85, 0.24, 1.2), '#9a9aa2')                                # stone
    sphere((0, 0.3, 1.35), 0.43, '#9a9aa2', (1, 0.28, 0.6))                          # rounded top
    box((0, 0.17, 0.95), (0.08, 0.04, 0.55), '#55555c'); box((0, 0.17, 1.08), (0.36, 0.04, 0.08), '#55555c')   # cross
    for (x, z) in ((-0.3, 0.3), (0.32, 0.55)): sphere((x, 0.16, z), 0.12, '#5a8a3a', (1.2, 0.4, 0.8))           # moss

# ---------- buildings: front faces -Y, fit one 80px tile ----------
def roof(col, ridge, w=3.3, depth=2.0, base=1.8, height=1.0, eave=0.25):
    half = depth / 2 + eave; L = math.hypot(half, height); ang = math.atan2(height, half)
    for s in (-1, 1):
        box((0, s * half / 2, base + height / 2), (w + 0.3, L, 0.14), col, (s * -ang, 0, 0))
    box((0, 0, base + height + 0.03), (w + 0.35, 0.18, 0.12), ridge)
def cottage():
    box((0, 0.3, 0.9), (3.0, 1.6, 1.8), '#ead8b0')                                   # plastered walls
    for x in (-1.45, -0.5, 0.5, 1.45): box((x, -0.52, 0.9), (0.12, 0.06, 1.8), '#6a4a2a')   # timber frame
    box((0, -0.52, 1.75), (3.0, 0.06, 0.12), '#6a4a2a'); box((0, -0.52, 0.06), (3.05, 0.08, 0.14), '#6a5a4a')
    box((0, -0.54, 0.55), (0.55, 0.06, 1.05), '#7a4a26'); sphere((0.17, -0.58, 0.55), 0.04, '#e8c050')   # door + knob
    for x in (-1.0, 1.0):
        box((x, -0.54, 1.05), (0.55, 0.06, 0.5), '#6a4a2a'); box((x, -0.56, 1.05), (0.45, 0.04, 0.4), '#8fd0ff')   # windows
        box((x, -0.58, 1.05), (0.04, 0.03, 0.4), '#6a4a2a'); box((x, -0.58, 1.05), (0.45, 0.03, 0.04), '#6a4a2a')
        box((x, -0.66, 0.77), (0.6, 0.18, 0.12), '#7a4a26')                          # flower box
        for k in (-0.2, 0, 0.2): sphere((x + k, -0.68, 0.88), 0.07, '#e04a5a' if k else '#f0d040')
    roof('#a8452e', '#6a2a1a', w=3.0, depth=1.6, base=1.8, height=0.95)
    box((0.9, 0.55, 2.55), (0.32, 0.32, 0.8), '#8a8a92'); box((0.9, 0.55, 2.98), (0.38, 0.38, 0.1), '#5a5a62')   # chimney
def inn():
    box((0, 0.3, 0.45), (3.2, 1.7, 0.9), '#8a8a92')                                  # stone ground floor
    for x in (-1.2, -0.4, 0.4, 1.2):
        for z in (0.2, 0.62): box((x + (0.2 if z > 0.5 else 0), -0.56, z), (0.7, 0.04, 0.36), '#9a9aa2')   # stones
    box((0, 0.3, 1.35), (3.2, 1.7, 0.9), '#d8c8a0')                                  # timber upper floor
    for x in (-1.55, -0.78, 0, 0.78, 1.55): box((x, -0.56, 1.35), (0.1, 0.06, 0.9), '#5a3a20')
    box((0, -0.56, 1.8), (3.2, 0.06, 0.1), '#5a3a20')
    box((0, -0.58, 0.5), (0.7, 0.06, 0.95), '#6a3e1e'); box((0, -0.6, 0.98), (0.76, 0.04, 0.08), '#3a2a1a')   # wide door
    for x in (-1.15, 1.15):
        box((x, -0.58, 0.5), (0.5, 0.05, 0.42), '#ffd070')                           # warm lit windows
        box((x, -0.6, 0.5), (0.04, 0.03, 0.42), '#3a2a1a')
    for x in (-0.6, 0.6): box((x, -0.58, 1.38), (0.45, 0.05, 0.4), '#8fd0ff')
    roof('#4a5a8a', '#2a3458', w=3.2, depth=1.7, base=1.8, height=0.95)
    cyl((0.95, -0.6, 1.75), (1.5, -0.6, 1.75), 0.04, '#3a2a1a')                      # sign post
    box((1.35, -0.62, 1.42), (0.5, 0.06, 0.4), '#7a4a26'); box((1.35, -0.66, 1.42), (0.2, 0.03, 0.22), '#f0c040')   # sign with a mug
    for x in (-1.55, 1.55): cyl((x, -0.85, 0.02), (x, -0.85, 0.6), 0.25, '#8a5a2a'); torus((x, -0.85, 0.3), 0.25, 0.03, '#3a3a40')   # barrels
    sphere((-0.55, -0.66, 1.0), 0.09, '#ffe080')                                     # lantern

# ---------- NPCs ----------
def innkeeper():
    legs('#5a4a3a', '#3a2a1c'); tunic('#f2eee0', '#5a3a20'); arms('#f2eee0', '#f0c8a0')
    box((0, -0.47, 0.9), (0.7, 0.06, 0.95), '#c8a878'); box((0, -0.5, 1.2), (0.3, 0.04, 0.2), '#a8885a')     # apron + pocket
    head('#f0c8a0', '#3a2a1c'); hair('#e8c860')
    box((0, -0.79, HEAD_Z - 0.44), (0.42, 0.06, 0.09), '#c8a040')                      # moustache
    x, y, z = LH; cyl((x, y - 0.22, z - 0.05), (x, y - 0.22, z + 0.35), 0.16, '#c8a060'); box((x, y - 0.22, z + 0.38), (0.34, 0.34, 0.08), '#ffffff')   # mug with foam
def merchant():
    robe('#5aa04a', '#3a6a2a'); arms('#5aa04a', '#f0c8a0')
    box((0, 0.5, 1.15), (0.9, 0.5, 1.0), '#8a5a2a'); box((0, 0.5, 1.7), (0.95, 0.55, 0.12), '#6a4020')            # backpack
    cyl((-0.3, 0.75, 1.6), (0.3, 0.75, 1.6), 0.13, '#c8a878')                        # rolled blanket
    head('#f0c8a0', '#3a5a2a'); hair('#a8683a', long=True)
    sphere((0, 0.1, HEAD_Z + 0.25), HEAD_R + 0.1, '#e0b040', (1.05, 1, 0.75))        # headscarf
    box((0, 0.55, HEAD_Z + 0.05), (0.3, 0.15, 0.5), '#e0b040')
    x, y, z = RH; sphere((x, y - 0.22, z), 0.2, '#c89a3a', (1, 1, 1.2)); sphere((x, y - 0.4, z + 0.05), 0.06, '#f0d040')   # coin purse

PROPS = {k: globals()[k] for k in ('tree', 'ore', 'herb', 'grave', 'cottage', 'inn', 'innkeeper', 'merchant')}
tiles = []
for pid, build in PROPS.items():
    if ONLY and pid not in ONLY: continue
    TALL = pid in ('innkeeper', 'merchant')   # people get adult proportions, props stay as they are
    fr = render_model(pid, build, prefix='prop3d'); tiles.append(fr[0])
    print('RENDERED', pid)
save_sheet(os.path.join(OUT, 'preview_props.png'), tiles, 8, 3)
print('DONE')
