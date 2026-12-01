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
TALL = True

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

RH = (-0.76, -0.16, 0.82); LH = (0.76, -0.16, 0.82)   # hands slightly out to the sides
GOLD, STEEL, LEATHER, DARK, WHITE = '#e8c050', '#c8ccd6', '#7a5232', '#2a2024', '#ffffff'

def torus(loc, R, r, col, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot); return _add(bpy.context.object, col)

# ---------- detailed chibi parts ----------
def face(blush=True):
    sphere((0, 0, HEAD_Z), HEAD_R, 'skin', (1, 0.95, 0.95))
    for s_ in (-1, 1):
        sphere((0.8 * s_, 0.02, HEAD_Z - 0.1), 0.14, 'skin', (0.6, 1, 1.1))                       # ears
        box((0.3 * s_, -0.74, HEAD_Z + 0.24), (0.22, 0.04, 0.04), 'hair3', (0, 0.12 * s_, 0))    # thin brows
    anime_eyes('eyes')
    # open cheerful smile: dark mouth with a pink tongue, plus blush
    box((0, -0.77, HEAD_Z - 0.47), (0.2, 0.045, 0.07), '#7a2a3a'); box((0, -0.79, HEAD_Z - 0.49), (0.11, 0.04, 0.03), '#f08a9a')
    if blush:
        for s_ in (-1, 1): box((0.46 * s_, -0.66, HEAD_Z - 0.36), (0.16, 0.05, 0.06), '#f4a0a0')
def hair_detailed(long=False, spiky=False):
    anime_hair('hair', 'hair2', long=long, spiky=spiky)
    if long:   # extra volume: wavy locks over the shoulders and down the back
        for s_ in (-1, 1):
            for k, (x, y, z0, z1) in enumerate(((0.72, 0.05, HEAD_Z - 0.2, HEAD_Z - 1.25), (0.6, 0.3, HEAD_Z - 0.1, HEAD_Z - 1.4))):
                cone((x * s_, y, z0), (x * s_ * 1.1, y + 0.05, z1), 0.2, 0.04, 'hair' if k else 'hair2', flat=0.8)
    box((0.42, -0.62, HEAD_Z + 0.32), (0.22, 0.05, 0.08), '#ff7aa8', (0, 0.4, 0))   # hair clip
    for s_ in (-1, 1):   # two long thin strands framing the face
        cone((0.5 * s_, -0.55, HEAD_Z + 0.25), (0.56 * s_, -0.62, HEAD_Z - 1.05), 0.07, 0.02, 'hair', flat=0.7)
def body_tunic(belt=LEATHER, buckle=GOLD, pouch=True):
    # oversized hoodie: flared hem, hood resting on the back, drawstrings and a kangaroo pocket
    cone((0, 0, 0.56), (0, 0, 1.6), 0.62, 0.42, 'tunic')
    torus((0, 0, 0.58), 0.62, 0.06, 'tunic3')                                        # hem band
    sphere((0, 0.38, 1.55), 0.36, 'tunic2', (1.2, 0.7, 0.8))                         # hood on the back
    torus((0, 0, 1.6), 0.4, 0.08, 'tunic2')                                          # collar
    for x in (-0.1, 0.1): cyl((x, -0.43, 1.55), (x, -0.5, 1.2), 0.025, '#f4f2f8')   # drawstrings
    box((0, -0.55, 0.9), (0.5, 0.06, 0.26), 'tunic3')                               # kangaroo pocket
    if pouch: box((0.42, -0.4, 0.6), (0.18, 0.12, 0.2), LEATHER, (0, 0, -0.6))
def body_robe(trim='tunic3', sash=None):
    # long coat to the knee, open over slim legs
    cone((0, 0, 0.3), (0, 0, 1.6), 0.66, 0.42, 'tunic')
    torus((0, 0, 0.32), 0.66, 0.06, trim); torus((0, 0, 1.6), 0.4, 0.08, trim)
    box((0, -0.56, 0.95), (0.08, 0.06, 1.25), trim, (math.radians(-10), 0, 0))
    sphere((0, 0.38, 1.55), 0.36, 'tunic2', (1.2, 0.7, 0.8))                         # hood on the back
    if sash: cyl((0, 0, 0.92), (0, 0, 1.04), 0.55, sash)
    legs_boots()
def legs_boots():
    # slim long legs and chunky sneakers with a thick white sole
    for x in (-0.18, 0.18):
        cyl((x, 0, 0.62), (x, 0, 0.14), 0.11, 'pants')
        sneakers(x, 'pants3', '#f4f2f8', '#ff8ac0')
def arms_detailed(sleeve='tunic', glove=None):
    arms(sleeve, glove or 'skin', cuff='tunic3')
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

# ---------- one shared street look for every class (after the user's reference sheet) ----------
WHITE_HOODIE, INK, PINK, CORD = '#f2f0f6', '#2a2540', '#ff7aa8', '#e8e6ee'
def street_base():
    # Built from the user's prompt: oversized white hoodie, mint-teal/black sleeves with strap prints,
    # mint hood lining with pink trim, mint diamond with a lighter inner diamond, ribbons from cuffs and hem,
    # pink backpack straps, black leggings, pink-white sneakers on black soles. The class colour replaces mint.
    for x in (-0.18, 0.18):
        cyl((x, 0, 0.62), (x, 0, 0.14), 0.105, 'pants')
        sneakers(x, PINK, INK, '#f4f2f8')                                                # pink shoe, black sole, white side
        box((x, -0.22, 0.17), (0.08, 0.14, 0.03), '#f4f2f8', (math.radians(-25), 0, 0))   # white laces
    cone((0, 0.02, 0.48), (0, 0, 1.5), 0.66, 0.44, WHITE_HOODIE)                       # oversized white hoodie
    cone((0, 0, 1.22), (0, 0, 1.5), 0.53, 0.44, 'tunic')                               # coloured yoke
    for s_ in (-1, 1): box((0.52 * s_, -0.05, 0.85), (0.14, 0.7, 0.55), 'tunic', (0, 0.15 * s_, 0))   # side panels
    box((0, -0.5, 1.1), (0.3, 0.04, 0.3), 'tunic', (0, math.radians(45), 0))             # big diamond emblem
    box((0, -0.53, 1.1), (0.15, 0.04, 0.15), '#f4fffb', (0, math.radians(45), 0))        # lighter inner diamond
    box((0, -0.56, 0.74), (0.52, 0.05, 0.26), '#dcd8e8')                                 # kangaroo pocket
    box((-0.3, -0.58, 0.58), (0.16, 0.03, 0.04), PINK); box((-0.08, -0.58, 0.58), (0.12, 0.03, 0.04), '#9a98a8')   # small print on the hem
    sphere((0, 0.44, 1.38), 0.34, 'tunic', (1.15, 0.6, 0.75))                            # hood down on the back...
    sphere((0, 0.36, 1.42), 0.27, '#9ee6cf', (1.1, 0.5, 0.65))                           # ...mint lining
    torus((0, 0.4, 1.42), 0.32, 0.03, PINK, (math.radians(70), 0, 0))                    # pink trim
    torus((0, 0, 1.5), 0.36, 0.07, WHITE_HOODIE)                                        # collar
    for x in (-0.1, 0.1): cyl((x, -0.43, 1.48), (x, -0.52, 1.1), 0.025, CORD)           # drawstrings
    for x in (-0.38, 0.32): cyl((x, -0.3, 0.5), (x + 0.03, -0.32, 0.3), 0.025, INK)     # ribbons hanging from the hem
    for s_ in (-1, 1):
        box((0.28 * s_, -0.42, 1.3), (0.08, 0.05, 0.75), PINK, (0, -0.12 * s_, 0))       # backpack straps
        # wide sleeves, arms held a little out to the sides
        sphere((0.54 * s_, 0, 1.45), 0.2, 'tunic')
        sphere((0.66 * s_, -0.06, 1.1), 0.23, INK, (1, 1, 1.35))
        box((0.68 * s_, -0.27, 1.12), (0.2, 0.03, 0.05), '#c8ccd6')                      # strap-and-buckle print
        box((0.68 * s_, -0.28, 1.12), (0.05, 0.03, 0.08), '#e8c050')
        box((0.62 * s_, -0.22, 1.32), (0.1, 0.03, 0.04), PINK)                           # small sleeve print
        torus((0.72 * s_, -0.12, 0.93), 0.11, 0.045, WHITE_HOODIE)                       # white cuff
        cyl((0.78 * s_, -0.12, 0.9), (0.82 * s_, -0.12, 0.6), 0.025, INK)                # ribbon from the cuff
        sphere((0.76 * s_, -0.16, 0.8), 0.12, 'skin')
    face(); hair_detailed(long=True)
    for s_ in (-1, 1):                                                                   # voluminous, slightly messy hair
        cone((0.5 * s_, 0.35, HEAD_Z - 0.2), (0.66 * s_, 0.42, HEAD_Z - 1.55), 0.28, 0.05, 'hair2', flat=0.8)
        cone((0.62 * s_, 0.1, HEAD_Z + 0.1), (0.86 * s_, 0.15, HEAD_Z - 0.6), 0.14, 0.02, 'hair', flat=0.6)   # messy side tufts
    cone((0, 0.45, HEAD_Z - 0.3), (0, 0.5, HEAD_Z - 1.65), 0.38, 0.06, 'hair', flat=0.6)

def mage():
    street_base(); staff('#5ad0ff', '#6a4a2a'); x, y, z = RH; torus((x - 0.08, y - 0.2, 2.32), 0.2, 0.03, GOLD)
def warrior():
    street_base(); gem_sword(); shield('#9c2e20', STEEL, GOLD)
def paladin():
    street_base(); mace('#e8d070', '#6a4a2a'); shield('#d8dde6', GOLD, GOLD)
    x, y, z = LH; box((x, y - 0.36, z + 0.2), (0.08, 0.03, 0.42), GOLD); box((x, y - 0.36, z + 0.26), (0.3, 0.03, 0.08), GOLD)
def priest():
    street_base(); staff('#ffe070', '#e8d8a0')
    for s in (-1, 1): box((-0.72 + 0.16 * s, -0.36, 2.0), (0.22, 0.06, 0.07), GOLD)
    sphere((0, 0.2, HEAD_Z + 0.95), 0.48, '#fff2a0', (1, 0.3, 0.25))                     # halo
def ranger():
    street_base(); quiver(); bow()
def robber():
    street_base(); dagger(STEEL, '#4a3020'); dagger_left()
def druid():
    street_base(); antlers(); staff('#7ad05a', '#6a4a2a', top='claw')
def summoner():
    street_base(); staff('#c8a0ff', '#4a3a60'); sphere((0.95, -0.35, 1.25), 0.2, '#e0c8ff')
    torus((0.95, -0.35, 1.25), 0.3, 0.025, '#c8a0ff', (math.radians(70), 0, 0))
def necromancer():
    street_base(); staff('#ece6d2', '#3a3a42', top='skull')

for _n in ('face', 'hair_detailed', 'hood_back', 'wizard_hat', 'antlers'): globals()[_n] = headpart(globals()[_n])
HEROES = {k: globals()[k] for k in ('mage', 'warrior', 'paladin', 'priest', 'ranger', 'robber', 'druid', 'summoner', 'necromancer')}
fronts = []
for cid, build in HEROES.items():
    if ONLY and cid not in ONLY: continue
    fr = render_model(cid, build, prefix='hero3d'); fronts.extend(fr)
    print('RENDERED', cid)
save_sheet(os.path.join(OUT, 'preview_heroes_base.png'), fronts, 8, 2)
print('DONE')
