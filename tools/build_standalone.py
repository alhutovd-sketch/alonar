"""Builds Alonar.html: the whole game in one file that opens with a double click.

Sprites are embedded as data: URIs, so the browser does not need a local server
(images loaded from file:// would block the canvas pixel reads the game uses
for recoloring sprites).

Run again after changing alonar-web/index.html or the sprites:
    python tools/build_standalone.py
"""
import base64
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'alonar-web' / 'index.html'
SPRITES = ROOT / 'alonar-web' / 'sprites'
OUT = ROOT / 'Alonar.html'


def main() -> None:
    html = SRC.read_text(encoding='utf-8')
    sprites = {
        p.stem: 'data:image/png;base64,' + base64.b64encode(p.read_bytes()).decode('ascii')
        for p in sorted(SPRITES.glob('*.png'))
    }
    # `sprites/${name}.png` template paths -> lookups in the embedded table
    html = re.sub(r'sprites/\$\{([^}]*)\}\.png', r'${__SPR[\1]}', html)
    # plain paths like sprites/hp.png in the markup
    html = re.sub(r'sprites/([A-Za-z0-9_]+)\.png', lambda m: sprites[m.group(1)], html)
    leftover = re.findall(r'sprites/', html)
    if leftover:
        raise SystemExit(f'Unreplaced sprite paths: {len(leftover)}')
    head = (
        '<!doctype html>\n<html lang="ru">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<style>body { margin: 0; }</style>\n'
        f'<script>window.__SPR = {json.dumps(sprites)};</script>\n'
    )
    OUT.write_text(head + html + '\n</html>\n', encoding='utf-8')
    print(f'Built {OUT.name}: {OUT.stat().st_size // 1024} KB, {len(sprites)} sprites embedded')


if __name__ == '__main__':
    main()
