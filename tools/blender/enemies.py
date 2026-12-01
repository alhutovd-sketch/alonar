"""Chibi enemy models for Alonar, built from primitives and rendered as 40x40 pixel sprites in 4 directions.

Run headless:  blender -b --factory-startup -P enemies.py -- <out_dir> [id ...]
Writes en3d_<id>_<forward|left|right|back>.png, preview_<id>.png (8x) and preview_all.png (forward views).
Colours follow ENEMY_LOOKS in the game so every enemy stays recognisable.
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

# ---------- the enemies (colours from ENEMY_LOOKS) ----------
def skeleton():
    skull('#fbf6e4', '#ff3a22')
    cyl((0, 0.05, 0.75), (0, 0.05, 1.5), 0.1, '#ddd3b6')
    for i, z in enumerate((1.38, 1.18, 0.98)):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.44 - 0.05 * i, minor_radius=0.075, location=(0, 0, z))
        o = bpy.context.object; o.scale = (1, 0.7, 1); _add(o, '#fbf6e4')
    box((0, 0, 0.62), (0.62, 0.36, 0.24), '#5a4f6a')
    for x in (-0.2, 0.2): cyl((x, 0, 0.55), (x, 0, 0.1), 0.09, '#fbf6e4'); box((x, -0.08, 0.06), (0.2, 0.34, 0.12), '#ddd3b6')
    for s in (-1, 1): cyl((0.5 * s, 0, 1.45), (0.62 * s, -0.12, 0.85), 0.08, '#fbf6e4'); sphere((0.64 * s, -0.14, 0.8), 0.12, '#ddd3b6'); sphere((0.5 * s, 0, 1.45), 0.13, '#fbf6e4')
    sword('#b5683a', '#6a4a2a')
def bandit():
    legs('#5a5a62', '#3a2a1c'); tunic('#8a6e52'); arms('#8a6e52', '#e8c094')
    head('#e8c094'); hair('#d0483a'); scarf('#4a3a30'); box((0, 0.05, HEAD_Z + 0.5), (1.5, 1.5, 0.14), '#5a3020'); dagger()
def cultist():
    robe('#5a2a5a', '#3a2038'); arms('#5a2a5a', '#d8c8c0'); hood('#7a2a4a')
    for x in (-0.24, 0.24): sphere((x, -0.66, HEAD_Z - 0.12), 0.09, '#ffd040')
    dagger('#d8c060', '#3a2038')
def shaman():
    legs('#6a5a3a', '#4a3020'); tunic('#c89a3a', '#6a3a20'); arms('#c89a3a', '#e0b080')
    head('#e0b080', '#2a2024'); hair('#7a3a2a', bangs=False, long=True); feathers(('#e04030', '#40a0e0', '#f0d040'))
    staff('#ffe04a', top='skull')
def shielder():
    legs('#4a5a7a', '#2a2a34'); armor('#6a7a9a', '#c8ccd6', '#3a4050'); arms('#6a7a9a', '#c8ccd6')
    helm('#d8d8d8', eyes='#8fd3ff', plume='#3a5a9a'); shield('#3a5a9a', '#c8ccd6', '#e0c060'); sword()
def dungeonkeeper():
    robe('#8a2a5a', '#c8a040'); arms('#8a2a5a', '#c8a090'); hood('#3a2a40')
    for x in (-0.24, 0.24): sphere((x, -0.66, HEAD_Z - 0.12), 0.09, '#ff40ff')
    horn('#c8a040', 0.8); staff('#ff40ff', '#3a2a40', top='claw')
def chief():
    legs('#3a3226', '#2a1c10'); tunic('#b8442c', '#2a2018'); arms('#b8442c', '#e0b080')
    for s in (-1, 1): sphere((0.56 * s, 0, 1.5), 0.28, '#7a6a5a', (1, 1, 0.8))
    head('#e0b080'); hair('#3a3a40'); beard('#3a3a40'); cape('#5a2a1a'); axe()
def darklord():
    robe('#5a1424', '#2c0812'); arms('#5a1424', '#c8c4d4'); cape('#1a0a10')
    head('#c8c4d4', '#ff2a2a', glow=True); hair('#ff6a6a', long=True); horn('#2a2024', 1.0); staff('#ff2a2a', '#2a1418')
def lich():
    robe('#7a4a9a', '#5a3478'); arms('#7a4a9a', '#dcd8ea'); cape('#3a1a4a')
    skull('#dcd8ea', '#60ff80'); crown('#f6e27a', '#60ff80'); staff('#60ff80', '#3a2a3a', top='claw')
def witch():
    robe('#5a8a5a', '#3a2a3a'); arms('#5a8a5a', '#c8d8b0')
    head('#c8d8b0', '#7ad1a0', glow=True); hair('#4a7a4a', bangs=False, long=True); witch_hat('#3a2a3a', '#7ad1a0'); staff('#7ad1a0', '#5a3a20')
def firelord():
    legs('#3a1410', '#2a0a08'); armor('#c84a20', '#ff8a2a', '#3a1410'); arms('#c84a20', '#e0b088')
    head('#e0b088', '#ffe04a', glow=True); flames('#ff6a2a', '#ffd040'); sword('#ffb040', '#3a1410', 1.1)
def colossus():
    legs('#4a6a8a', '#2a4a6a'); armor('#6aaee0', '#e8f6ff', '#3a5a7a'); arms('#6aaee0', '#c8d8e8')
    helm('#a8d8f8', '#1a3a5a', eyes='#e8faff', horns='#e8f6ff'); mace('#e8f6ff', '#3a5a7a')
def dragonknight():
    legs('#3a3a40', '#2a2a30'); armor('#d43a2a', '#f0a040', '#3a3a40'); arms('#d43a2a', '#e0b088'); cape('#f0a040')
    helm('#d43a2a', eyes='#ffe04a', horns='#f0a040'); spear('#f0a040'); shield('#d43a2a', '#f0a040', '#ffe04a')
def abysslord():
    robe('#4a2a6a', '#2a1a3a'); arms('#4a2a6a', '#c8b0d0'); wings('#2a1a3a')
    hood('#7a2a9a', '#120818')
    for x in (-0.24, 0.24): sphere((x, -0.66, HEAD_Z - 0.12), 0.09, '#ff40ff')
    scythe()
def archdemon():
    legs('#2a0a0a', '#1a0606'); armor('#3a0a1a', '#ff2a2a', '#2a0a0a'); arms('#c87888', '#c87888'); wings('#5a0a1a')
    head('#c87888', '#ff2a5a', glow=True); hair('#ff2a2a', bangs=False); horn('#1a0a0a', 0.9); sword('#ff2a2a', '#1a0a0a', 1.15)
def eternalguard():
    legs('#3a3050', '#2a2040'); armor('#c8c0d8', '#ffd700', '#3a3050'); arms('#c8c0d8', '#e8e0f0'); cape('#ffd700')
    helm('#e8e0f0', eyes='#ffd700', plume='#ffd700'); spear('#ffd700'); shield('#c8c0d8', '#ffd700', '#ffd700')
def astralguard():
    legs('#385878', '#284868'); armor('#c8e0ff', '#8fd3ff', '#385878'); arms('#c8e0ff', '#d8e8f8'); cape('#385878')
    helm('#d8e8f8', eyes='#8fd3ff', plume='#8fd3ff'); disc((0, 0.35, HEAD_Z + 0.2), 0.85, 0.05, '#8fd3ff'); staff('#8fd3ff', '#c8e0ff')

ENEMIES = {k: v for k, v in globals().items() if callable(v) and k in (
    'skeleton', 'bandit', 'cultist', 'shaman', 'shielder', 'dungeonkeeper', 'chief', 'darklord', 'lich', 'witch', 'firelord',
    'colossus', 'dragonknight', 'abysslord', 'archdemon', 'eternalguard', 'astralguard')}


fronts = []
for eid in ENEMIES:
    if ONLY and eid not in ONLY: continue
    fr = render_model(eid, ENEMIES[eid]); fronts.append(fr[0])
    save_sheet(os.path.join(OUT, f'preview_{eid}.png'), fr, 4, 6)
    print('RENDERED', eid)
save_sheet(os.path.join(OUT, 'preview_all.png'), fronts, 8, 5)
print('DONE')
