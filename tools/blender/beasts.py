"""Beast models for Alonar (boars, wolves, spiders, snake, fungus, bat, golem, ghosts), 40x40 sprites in 4 directions.

Run headless:  blender -b --factory-startup -P beasts.py -- <out_dir> [id ...]
The model faces -Y (towards the camera, the game's 'back' sprite); its length runs along +Y.
Colours follow the old pixel beasts of the game.
"""
import os, sys
ARGS = sys.argv[sys.argv.index('--') + 1:]
OUT = ARGS[0]
ONLY = set(ARGS[1:])
os.makedirs(OUT, exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib.py'), encoding='utf-8').read())
RES = 80
BANDS4 = True

def eyes(y, z, dx, col, r=0.08):
    for s in (-1, 1): sphere((dx * s, y, z), r, col)

# ---------- boars ----------
def boar_body(fur, dark, snout, tusk, eye, size=1.0, tusk_len=0.35):
    k = size
    sphere((0, 0.25 * k, 0.95 * k), 0.95 * k, fur, (0.78, 1.25, 0.72))                       # body
    cone((0, -0.6 * k, 1.55 * k), (0, 1.2 * k, 1.5 * k), 0.16 * k, 0.05 * k, dark, flat=0.6)   # bristle ridge
    sphere((0, -0.95 * k, 0.95 * k), 0.58 * k, fur, (0.95, 1.0, 0.9))                         # head
    cyl((0, -1.25 * k, 0.8 * k), (0, -1.55 * k, 0.78 * k), 0.24 * k, snout)                     # snout
    disc((0, -1.56 * k, 0.78 * k), 0.24 * k, 0.04, '#7a4a3a')
    for s in (-1, 1):
        cone((0.22 * s * k, -1.35 * k, 0.65 * k), (0.3 * s * k, -1.5 * k, (0.65 + tusk_len) * k), 0.07 * k, 0.01, tusk)   # tusks
        cone((0.35 * s * k, -0.8 * k, 1.35 * k), (0.5 * s * k, -0.65 * k, 1.65 * k), 0.13 * k, 0.02, dark, flat=0.5)        # ears
    eyes(-1.33 * k, 1.08 * k, 0.24 * k, eye, 0.07 * k)
    for x in (-0.38, 0.38):
        for y in (-0.45, 0.85):
            cyl((x * k, y * k, 0.55 * k), (x * k, y * k, 0.05), 0.15 * k, dark)
    cone((0, 1.3 * k, 1.0 * k), (0, 1.55 * k, 0.75 * k), 0.06 * k, 0.02, dark)                # tail
def boar(): boar_body('#8a6240', '#5a3e26', '#d8a08a', '#f2ecd8', '#1a1410')
def boss():  # Ancient tusker: bigger, darker, red eyes and long tusks
    boar_body('#5e3a2e', '#3a2018', '#b88070', '#fff6dc', '#ff3a2a', size=1.12, tusk_len=0.55)
    for s in (-1, 1): box((0.42 * s, -0.2, 1.35), (0.06, 0.5, 0.05), '#c87a6a', (0, 0, 0.3 * s))   # scars
def frostboar():
    boar_body('#d8ecf8', '#5a88a8', '#c8dcec', '#8fd3ff', '#2a4a6a', size=1.05, tusk_len=0.45)
    for y, h in ((-0.4, 0.5), (0.1, 0.6), (0.6, 0.5), (1.0, 0.4)): cone((0, y, 1.5), (0, y + 0.1, 1.5 + h), 0.16, 0.0, '#8fd3ff')   # ice spikes

# ---------- wolves ----------
def wolf_body(fur, dark, light, eye, thorns=None):
    sphere((0, 0.2, 1.05), 0.8, fur, (0.62, 1.3, 0.6))
    sphere((0, -0.45, 1.15), 0.62, light, (0.75, 0.6, 0.8))                                    # chest ruff
    sphere((0, -0.95, 1.45), 0.48, fur, (0.95, 1.0, 0.9))                                     # head
    cone((0, -1.2, 1.35), (0, -1.65, 1.28), 0.24, 0.1, light)                                 # muzzle
    sphere((0, -1.66, 1.3), 0.08, '#1a1418')                                                  # nose
    for s in (-1, 1): cone((0.24 * s, -0.85, 1.75), (0.32 * s, -0.85, 2.2), 0.14, 0.01, dark, flat=0.6)   # ears
    eyes(-1.3, 1.55, 0.2, eye, 0.07)
    for x in (-0.3, 0.3):
        for y in (-0.5, 0.85): cyl((x, y, 0.75), (x, y, 0.05), 0.12, dark)
    cone((0, 1.15, 1.2), (0, 1.75, 1.6), 0.22, 0.05, fur)                                     # tail
    if thorns:
        for y, h in ((-0.6, 0.45), (-0.2, 0.55), (0.2, 0.55), (0.6, 0.45), (1.0, 0.35)):
            for s in (-1, 1): cone((0.25 * s, y, 1.45), (0.4 * s, y + 0.1, 1.45 + h), 0.09, 0.0, thorns)
def wolf(): wolf_body('#8a8f98', '#3a3d44', '#c8ccd2', '#f0d040')
def thornbeast(): wolf_body('#6a7a3a', '#3a4420', '#a8b070', '#ff8a2a', thorns='#d8c070')

# ---------- spiders ----------
def spider_body(body, dark, mark, eye, crown_col=None, size=1.0):
    k = size
    sphere((0, 0.55 * k, 0.85 * k), 0.75 * k, body, (1, 1.1, 0.85))                           # abdomen
    sphere((0, 0.35 * k, 1.35 * k), 0.22 * k, mark, (1.2, 1, 0.5))                             # mark on the back
    sphere((0, -0.4 * k, 0.7 * k), 0.48 * k, dark, (1, 1, 0.85))                               # head
    for s in (-1, 1):
        for i, y in enumerate((-0.6, -0.25, 0.1, 0.45)):
            kx, ky = 0.85 * s * k, (y - 0.15 + 0.12 * i) * k
            cyl((0.25 * s * k, y * k, 0.75 * k), (kx, ky, 1.25 * k), 0.07 * k, dark)
            cyl((kx, ky, 1.25 * k), (1.12 * s * k, ky - 0.1 * k, 0.12), 0.06 * k, dark)
        cone((0.12 * s * k, -0.8 * k, 0.55 * k), (0.1 * s * k, -0.95 * k, 0.3 * k), 0.06 * k, 0.0, '#e8e0d0')   # fangs
    for x, z in ((-0.16, 0.85), (0.16, 0.85), (-0.3, 0.75), (0.3, 0.75)): sphere((x * k, -0.82 * k, z * k), 0.07 * k, eye)
    if crown_col: crown_small(crown_col, (0, -0.4 * k, 1.1 * k))
def crown_small(col, c):
    x, y, z = c
    cyl((x, y, z), (x, y, z + 0.14), 0.3, col)
    for a in range(0, 360, 60): cone((x + 0.27 * math.cos(math.radians(a)), y + 0.27 * math.sin(math.radians(a)), z + 0.12), (x + 0.27 * math.cos(math.radians(a)), y + 0.27 * math.sin(math.radians(a)), z + 0.32), 0.06, 0.0, col)
def spider(): spider_body('#4a3658', '#1a141e', '#9a6ac0', '#ff3a2a', size=0.88)
def arachna(): spider_body('#7a2a6a', '#2a0a24', '#ff7ad0', '#ffe04a', crown_col='#f0c040', size=0.95)

# ---------- others ----------
def snake():
    for i, (r, z) in enumerate(((0.62, 0.2), (0.5, 0.45), (0.38, 0.68))):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.18, location=(0, 0.15, z)); _add(bpy.context.object, '#5ac05a' if i % 2 == 0 else '#3a9a3a')
    cone((0, 0.1, 0.8), (0, -0.35, 1.6), 0.2, 0.16, '#5ac05a')                                # raised neck
    box((0, -0.45, 1.25), (0.16, 0.08, 0.7), '#e8d070', (math.radians(-25), 0, 0))             # belly scales
    sphere((0, -0.5, 1.72), 0.3, '#5ac05a', (1, 1.3, 0.75))                                     # head
    eyes(-0.78, 1.8, 0.16, '#ffd040', 0.06)
    for s in (-1, 1): cone((0.08 * s, -0.82, 1.64), (0.08 * s, -0.86, 1.44), 0.04, 0.0, '#f6f0e0')   # fangs
    box((0, -0.95, 1.67), (0.05, 0.25, 0.03), '#ff5a6a')                                       # tongue
def fungus():
    cyl((0, 0, 0.05), (0, 0, 1.25), 0.42, '#d8c8a0')                                           # stem
    sphere((0, 0, 1.45), 1.0, '#c05050', (1, 1, 0.62))                                         # cap
    cyl((0, 0, 1.18), (0, 0, 1.3), 0.95, '#a84040')
    for x, y, z in ((0, -0.5, 1.95), (-0.55, -0.55, 1.7), (0.55, -0.55, 1.7), (-0.2, 0.2, 2.05), (0.5, 0.3, 1.85), (-0.6, 0.35, 1.8)): sphere((x, y, z), 0.15, '#f0e8e0', (1, 1, 0.6))
    for s in (-1, 1): box((0.17 * s, -0.42, 0.85), (0.1, 0.05, 0.16), '#2a2a2a')               # eyes
    box((0, -0.42, 0.62), (0.22, 0.05, 0.06), '#2a2a2a')
    for s in (-1, 1): cyl((0.4 * s, -0.05, 0.75), (0.7 * s, -0.25, 0.45), 0.08, '#d8c8a0')     # little arms
def bat():
    sphere((0, 0, 1.4), 0.42, '#5a4a6a', (1, 0.9, 1.05))
    for s in (-1, 1):
        cone((0.3 * s, 0.05, 1.5), (1.45 * s, 0.75, 1.85), 0.5, 0.05, '#2a1e34', flat=0.3)
        cone((0.3 * s, 0.05, 1.35), (1.25 * s, 0.7, 1.0), 0.35, 0.03, '#2a1e34', flat=0.3)
        cone((0.2 * s, -0.05, 1.7), (0.3 * s, 0, 2.15), 0.11, 0.0, '#5a4a6a', flat=0.5)          # ears
        cone((0.1 * s, -0.38, 1.3), (0.1 * s, -0.42, 1.15), 0.035, 0.0, '#f6f0e0')
    eyes(-0.38, 1.48, 0.15, '#ff4040', 0.07)
    for s in (-1, 1): cyl((0.12 * s, 0, 1.0), (0.12 * s, 0, 0.75), 0.04, '#2a1e34')
def golem():
    box((0, 0.1, 1.25), (1.25, 1.15, 1.05), '#8a7a62', (0, 0, 0.04))                             # torso
    box((0, -0.05, 2.1), (0.7, 0.6, 0.55), '#8a7a62', (0, 0, -0.05))                           # head
    box((0, -0.36, 2.12), (0.5, 0.06, 0.12), '#3e3428')
    eyes(-0.4, 2.13, 0.15, '#60e0ff', 0.07)
    for s in (-1, 1):
        box((0.85 * s, 0, 1.45), (0.5, 0.75, 0.5), '#6e6250')                                  # shoulders
        box((0.92 * s, -0.05, 0.85), (0.42, 0.45, 0.8), '#8a7a62')                              # arms
        box((0.95 * s, -0.1, 0.35), (0.55, 0.55, 0.4), '#6e6250')                               # fists
        box((0.33 * s, 0, 0.35), (0.42, 0.5, 0.7), '#6e6250')                                   # legs
    for x, z in ((-0.3, 1.5), (0.25, 1.05), (0.1, 1.7)): box((x, -0.43, z), (0.25, 0.04, 0.05), '#60e0ff', (0, 0.6, 0))   # glowing cracks
def ghost_body(main, shade, face):
    sphere((0, 0, 1.75), 0.78, main, (1, 0.9, 1.0))
    cone((0, 0, 1.6), (0, 0.15, 0.25), 0.78, 0.25, main)
    for s in (-1, 0, 1): cone((0.4 * s, 0.1, 0.45), (0.5 * s, 0.35, 0.05), 0.22, 0.02, shade)    # tattered tail
    for s in (-1, 1): cone((0.6 * s, -0.1, 1.45), (1.0 * s, -0.3, 1.0), 0.18, 0.05, main)       # arms
    for s in (-1, 1): sphere((0.26 * s, -0.66, 1.82), 0.14, face, (1, 0.5, 1.3))
    sphere((0, -0.7, 1.45), 0.13, face, (1.2, 0.5, 0.9))                                         # mouth
def ghost(): ghost_body('#c8d8f0', '#6a7a9a', '#203040')
def blinker():
    ghost_body('#b89ae8', '#6a4a9a', '#ffffff')
    for x, z in ((-1.1, 2.2), (1.05, 1.0), (0.9, 2.4), (-0.95, 0.6)): sphere((x, 0, z), 0.1, '#ffffff')   # sparkles
def frostwisp():
    ghost_body('#bfe6ff', '#6aa8d8', '#1a3a5a')
    for a in range(0, 360, 60): cone((0, 0, 2.5), (0.5 * math.cos(math.radians(a)), 0.5 * math.sin(math.radians(a)), 2.95), 0.1, 0.0, '#e8faff')   # ice crown

BEASTS = {k: globals()[k] for k in ('boar', 'boss', 'frostboar', 'wolf', 'thornbeast', 'spider', 'arachna', 'snake', 'fungus', 'bat', 'golem', 'ghost', 'blinker', 'frostwisp')}

fronts = []
for bid, build in BEASTS.items():
    if ONLY and bid not in ONLY: continue
    fr = render_model(bid, build); fronts.append(fr[0]); fronts.append(fr[1])
    save_sheet(os.path.join(OUT, f'preview_{bid}.png'), fr, 4, 6)
    print('RENDERED', bid)
save_sheet(os.path.join(OUT, 'preview_beasts.png'), fronts, 8, 5)
print('DONE')
