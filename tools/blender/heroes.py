"""Detailed hero models for the 9 Alonar classes, 80x80 sprites in 4 directions (hero3d_<class>_<dir>.png).

Run headless:  blender -b --factory-startup -P heroes.py -- <out_dir> [class ...]
Clothes, hair, skin and eyes are painted in the game's base hero palette (HERO_GROUPS, 4 shades by light),
so the game still recolours them per class (LOOKS), per skin (SKINS) and by armour rarity (QLOOK).
Weapons, metal, leather and trinkets keep their own colours.
"""
import os, sys
ARGS = sys.argv[sys.argv.index('--') + 1:]
OUT = ARGS[0]
ONLY = set(ARGS[1:])
os.makedirs(OUT, exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib.py'), encoding='utf-8').read())
RES = 80
BANDS4 = True

# HERO_GROUPS from the game.
G = {
    'hair':  ['#fcf6dc', '#e4d6bc', '#bcb28c', '#84866c'],
    'tunic': ['#fce684', '#ecce3c', '#c49e3c', '#7c621c'],
    'pants': ['#7c9634', '#54722c', '#34461c', '#1c321c'],
    'skin':  ['#fcdaac', '#ecb284', '#d48e54'],
    'eyes':  ['#2c466c'],
}
KEYS = {'hair': '#ff00f0', 'hair2': '#ff00c8', 'hair3': '#ff00a0', 'tunic': '#00fff0', 'tunic2': '#00ffc8', 'tunic3': '#00ffa0',
        'pants': '#f0ff00', 'pants2': '#c8ff00', 'pants3': '#a0ff00', 'skin': '#ff7f01', 'skin2': '#ff4001', 'eyes': '#0101ff'}
REG.update(KEYS)
for name, key in KEYS.items():
    g = name.rstrip('0123456789')
    PALETTE_REGIONS[key] = G[g] if name == g and g != 'eyes' else [G[g][int(name[-1])] if name[-1].isdigit() else G[g][0]]

GOLD, STEEL, LEATHER, DARK, WHITE = '#e8c050', '#c8ccd6', '#7a5232', '#2a2024', '#ffffff'

def torus(loc, R, r, col, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot); return _add(bpy.context.object, col)

# ---------- detailed chibi parts ----------
def face(blush=True):
    sphere((0, 0, HEAD_Z), HEAD_R, 'skin', (1, 0.95, 0.95))
    for s in (-1, 1):
        sphere((0.74 * s, 0.02, HEAD_Z - 0.08), 0.15, 'skin', (0.6, 1, 1.1))                    # ears
        box((0.27 * s, -0.7, HEAD_Z - 0.1), (0.2, 0.06, 0.26), WHITE)                            # eye whites
        box((0.25 * s, -0.73, HEAD_Z - 0.12), (0.13, 0.06, 0.22), 'eyes')                        # iris
        box((0.21 * s, -0.76, HEAD_Z - 0.04), (0.05, 0.04, 0.06), WHITE)                         # highlight
        box((0.27 * s, -0.69, HEAD_Z + 0.12), (0.22, 0.05, 0.05), 'hair3', (0, 0.15 * s, 0))    # brows
        if blush: box((0.42 * s, -0.62, HEAD_Z - 0.32), (0.14, 0.05, 0.07), '#f2a08a')
    box((0, -0.73, HEAD_Z - 0.36), (0.14, 0.05, 0.045), '#a8503a')                               # mouth
def hair_detailed(long=False, spiky=False):
    sphere((0, 0.12, HEAD_Z + 0.13), HEAD_R + 0.07, 'hair', (1.02, 0.98, 0.95))
    for i, x in enumerate((-0.42, -0.14, 0.14, 0.42)):                                            # bangs as strands
        cone((x * 1.1, -0.5, HEAD_Z + 0.6), (x * 1.25, -0.72, HEAD_Z + 0.18 - 0.06 * (i % 2)), 0.17, 0.03, 'hair' if i % 2 else 'hair2', flat=0.7)
    for s in (-1, 1): cone((0.62 * s, -0.2, HEAD_Z + 0.3), (0.7 * s, -0.35, HEAD_Z - 0.35), 0.15, 0.04, 'hair', flat=0.7)   # side locks
    if spiky:
        for x, y in ((-0.3, 0.1), (0.05, 0.25), (0.35, 0.05), (0, -0.2)): cone((x, y, HEAD_Z + 0.55), (x * 1.5, y + 0.2, HEAD_Z + 1.0), 0.18, 0.02, 'hair')
    if long:
        box((0, 0.42, HEAD_Z - 0.55), (1.12, 0.32, 0.95), 'hair')
        for x in (-0.35, 0, 0.35): cone((x, 0.5, HEAD_Z - 0.9), (x, 0.55, HEAD_Z - 1.25), 0.15, 0.03, 'hair2', flat=0.6)
def body_tunic(belt=LEATHER, buckle=GOLD, pouch=True):
    cone((0, 0, 0.55), (0, 0, 1.6), 0.5, 0.42, 'tunic')
    torus((0, 0, 1.6), 0.4, 0.07, 'tunic3'); torus((0, 0, 0.58), 0.5, 0.06, 'tunic3')           # collar, hem
    box((0, -0.43, 1.25), (0.08, 0.05, 0.5), 'tunic3')                                            # front seam
    cyl((0, 0, 0.8), (0, 0, 0.93), 0.52, belt); box((0, -0.52, 0.865), (0.18, 0.06, 0.16), buckle)
    if pouch: box((0.38, -0.36, 0.72), (0.2, 0.12, 0.22), LEATHER, (0, 0, -0.6))
def body_robe(trim='tunic3', sash=None):
    cone((0, 0, 0.02), (0, 0, 1.6), 0.72, 0.42, 'tunic')
    torus((0, 0, 0.1), 0.7, 0.07, trim); torus((0, 0, 1.6), 0.4, 0.07, trim)
    box((0, -0.55, 0.8), (0.1, 0.06, 1.45), trim, (math.radians(-12), 0, 0))
    if sash: cyl((0, 0, 0.92), (0, 0, 1.04), 0.53, sash)
    for x in (-0.2, 0.2): box((x, -0.6, 0.05), (0.2, 0.22, 0.1), DARK)
def legs_boots():
    for x in (-0.2, 0.2):
        cyl((x, 0, 0.62), (x, 0, 0.3), 0.15, 'pants')
        cyl((x, 0, 0.34), (x, -0.02, 0.1), 0.17, 'pants3')                                        # boot
        torus((x, 0, 0.35), 0.17, 0.04, 'pants2')                                                 # cuff
        box((x, -0.1, 0.07), (0.26, 0.4, 0.14), 'pants3'); box((x, -0.1, 0.01), (0.27, 0.42, 0.03), DARK)   # foot + sole
def arms_detailed(sleeve='tunic', glove=None):
    for s in (-1, 1):
        sphere((0.5 * s, 0, 1.45), 0.17, sleeve)
        cyl((0.5 * s, 0, 1.45), (0.62 * s, -0.12, 0.92), 0.13, sleeve)
        torus((0.62 * s, -0.12, 0.95), 0.13, 0.04, 'tunic3')
        sphere((0.64 * s, -0.16, 0.82), 0.14, glove or 'skin')
def emblem(col, kind='cross', z=1.2):
    if kind == 'cross': box((0, -0.47, z), (0.08, 0.04, 0.3), col); box((0, -0.47, z + 0.05), (0.24, 0.04, 0.08), col)
    elif kind == 'star':
        for a in (0, 60, 120): box((0, -0.47, z), (0.06, 0.04, 0.26), col, (0, math.radians(a), 0))
    elif kind == 'skull':
        sphere((0, -0.46, z), 0.12, '#ece6d2', (1, 0.5, 1))
        for dx in (-0.05, 0.05): box((dx, -0.52, z), (0.04, 0.02, 0.04), DARK)
def hood_back(col, peak=True):
    sphere((0, 0.2, HEAD_Z + 0.08), HEAD_R + 0.12, col, (1.06, 0.95, 1.02))
    if peak: cone((0, 0.32, HEAD_Z + 0.6), (0, 0.6, HEAD_Z + 1.0), 0.36, 0.05, col)
    torus((0, -0.42, HEAD_Z + 0.02), 0.62, 0.07, col + '3', (math.radians(80), 0, 0))           # hood rim
def wizard_hat():
    disc((0, 0.05, HEAD_Z + 0.58), 0.95, 0.08, 'tunic3', axis='z')
    cone((0, 0.05, HEAD_Z + 0.58), (-0.15, 0.4, HEAD_Z + 1.05), 0.56, 0.04, 'tunic')
    cyl((0, 0.05, HEAD_Z + 0.62), (0, 0.05, HEAD_Z + 0.74), 0.55, GOLD)
def bow(wood='#8a5a2a', string='#e8e0d0'):
    x, y, z = LH
    pts = [(x + 0.12 + 0.28 * math.cos(math.radians(t)), y - 0.2, z + 0.25 + 0.8 * math.sin(math.radians(t))) for t in range(-90, 91, 20)]
    for p0, p1 in zip(pts, pts[1:]): cyl(p0, p1, 0.06, wood)
    cyl(pts[0], pts[-1], 0.02, string)
    box((x + 0.4, y - 0.2, z + 0.25), (0.08, 0.1, 0.22), LEATHER)
def quiver():
    cyl((-0.25, 0.42, 0.8), (0.15, 0.45, 1.75), 0.16, LEATHER)
    torus((0.12, 0.45, 1.68), 0.16, 0.035, GOLD)
    for dx in (-0.08, 0, 0.08): cone((0.12 + dx, 0.45, 1.7), (0.2 + dx, 0.47, 2.0), 0.05, 0.0, '#e8e0d0')
    box((0, -0.42, 1.2), (0.12, 0.04, 0.9), LEATHER, (0, math.radians(35), 0))                    # strap across the chest
def dagger_left(blade=STEEL, hilt='#4a3020'):
    x, y, z = LH
    box((x, y - 0.2, z), (0.08, 0.08, 0.2), hilt); box((x, y - 0.2, z + 0.12), (0.22, 0.08, 0.05), GOLD); box((x, y - 0.2, z + 0.36), (0.14, 0.05, 0.44), blade)
def antlers(col='#c8a878'):
    for s in (-1, 1):
        cone((0.35 * s, 0.05, HEAD_Z + 0.55), (0.6 * s, 0.1, HEAD_Z + 1.02), 0.07, 0.03, col)
        cone((0.5 * s, 0.08, HEAD_Z + 0.85), (0.78 * s, 0.1, HEAD_Z + 0.95), 0.04, 0.01, col)
        sphere((0.3 * s, -0.25, HEAD_Z + 0.55), 0.12, '#5ab04a', (1, 0.5, 0.7))                   # leaves in the hair
def gem_sword():
    sword(STEEL, '#5a3a20'); x, y, z = RH
    sphere((x, y - 0.27, z + 0.14), 0.06, '#e03a3a'); box((x, y - 0.27, z + 0.75), (0.05, 0.02, 0.8), '#9aa0ac')

def mage():
    body_robe('tunic3', sash=GOLD); arms_detailed(); face(); hair_detailed(); wizard_hat(); emblem(GOLD, 'star', 1.25)
    staff('#5ad0ff', '#6a4a2a'); x, y, z = RH; torus((x - 0.08, y - 0.2, 2.32), 0.2, 0.03, GOLD)
def warrior():
    legs_boots(); body_tunic(); arms_detailed(glove=LEATHER)
    for s in (-1, 1):
        sphere((0.56 * s, 0, 1.5), 0.27, 'hair', (1, 1, 0.8))
        for k in (-1, 1): sphere((0.56 * s + 0.12 * k, -0.2, 1.62), 0.035, GOLD)                 # rivets
    face(); sphere((0, 0.2, HEAD_Z + 0.2), HEAD_R + 0.06, 'hair', (1.04, 0.95, 0.92)); box((0, -0.56, HEAD_Z + 0.46), (1.0, 0.24, 0.2), 'hair3', (math.radians(-20), 0, 0))
    box((0, -0.78, HEAD_Z + 0.12), (0.09, 0.06, 0.36), 'hair3'); cone((0, 0.3, HEAD_Z + 0.85), (0, 0.75, HEAD_Z + 0.95), 0.12, 0.03, '#c03020')   # nose guard, plume
    gem_sword(); shield('#9c2e20', STEEL, GOLD)
def paladin():
    legs_boots(); armor('tunic', 'hair', 'pants3'); arms_detailed(glove=STEEL); cape('pants'); emblem(GOLD, 'cross', 1.2)
    face(); hair_detailed(); mace('#e8d070', '#6a4a2a'); shield('#d8dde6', GOLD, GOLD)
    x, y, z = LH; box((x, y - 0.36, z + 0.2), (0.08, 0.03, 0.42), GOLD); box((x, y - 0.36, z + 0.26), (0.3, 0.03, 0.08), GOLD)   # cross on the shield
def priest():
    body_robe('pants', sash=GOLD); arms_detailed(); face(); hair_detailed(long=True)
    for x in (-0.2, 0.2): box((x, -0.52, 1.0), (0.12, 0.05, 1.0), GOLD, (math.radians(-10), 0, 0))   # stole
    staff('#ffe070', '#e8d8a0')
    for s in (-1, 1): box((-0.72 + 0.16 * s, -0.36, 2.0), (0.22, 0.06, 0.07), GOLD)
    sphere((0, 0.2, HEAD_Z + 0.95), 0.48, '#fff2a0', (1, 0.3, 0.25))                              # halo
def ranger():
    legs_boots(); body_tunic(); arms_detailed(glove=LEATHER); quiver()
    face(); hood_back('hair'); box((0, -0.62, HEAD_Z + 0.42), (0.95, 0.2, 0.22), 'hair', (math.radians(-20), 0, 0))
    cone((0.45, 0.2, HEAD_Z + 0.5), (0.85, 0.35, HEAD_Z + 0.9), 0.06, 0.02, '#e04030', flat=0.4)    # feather
    bow()
def robber():
    legs_boots(); body_tunic(pouch=False); arms_detailed(glove=DARK)
    for dx in (-0.3, 0.3): box((dx, -0.48, 0.75), (0.08, 0.06, 0.3), STEEL)                          # throwing knives on the belt
    face(blush=False); hair_detailed(spiky=True); box((0, -0.62, HEAD_Z - 0.38), (0.9, 0.3, 0.28), 'hair3')   # mask
    box((0, 0.05, HEAD_Z + 0.48), (1.5, 1.5, 0.1), 'hair3'); cone((0.55, 0.55, HEAD_Z + 0.4), (0.85, 0.95, HEAD_Z - 0.1), 0.08, 0.02, 'hair3', flat=0.4)
    dagger(STEEL, '#4a3020'); dagger_left()
def druid():
    legs_boots(); body_tunic(belt='#5a3a20'); arms_detailed(); cape('tunic3')
    for s in (-1, 1): sphere((0.56 * s, -0.05, 1.55), 0.16, '#5ab04a', (1.2, 0.8, 0.5))             # leaf pauldrons
    face(); hair_detailed(long=True); antlers(); staff('#7ad05a', '#6a4a2a', top='claw')
def summoner():
    body_robe('pants', sash=GOLD); arms_detailed(); face(); hair_detailed(long=True); emblem('#e0c8ff', 'star', 1.25)
    staff('#c8a0ff', '#4a3a60'); sphere((0.95, -0.35, 1.25), 0.2, '#e0c8ff')
    torus((0.95, -0.35, 1.25), 0.3, 0.025, '#c8a0ff', (math.radians(70), 0, 0))
def necromancer():
    body_robe('pants3', sash='#5a4a6a'); arms_detailed(); cape('pants'); emblem('#ece6d2', 'skull', 1.25)
    face(blush=False); hair_detailed(long=True); hood_back('pants', peak=False)
    staff('#ece6d2', '#3a3a42', top='skull')

HEROES = {k: globals()[k] for k in ('mage', 'warrior', 'paladin', 'priest', 'ranger', 'robber', 'druid', 'summoner', 'necromancer')}
fronts = []
for cid, build in HEROES.items():
    if ONLY and cid not in ONLY: continue
    fr = render_model(cid, build, prefix='hero3d'); fronts.extend(fr)
    print('RENDERED', cid)
save_sheet(os.path.join(OUT, 'preview_heroes_base.png'), fronts, 8, 2)
print('DONE')
