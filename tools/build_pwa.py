"""Builds docs/: Alonar as an installable web app that also works offline.

Upload the whole docs/ folder to any HTTPS static host (GitHub Pages, Netlify, Cloudflare Pages, Vercel).
Phones can then install it: Android Chrome shows "Install app", iPhone Safari uses Share -> "На экран «Домой»".
A service worker only runs over HTTPS or on localhost, so opening docs/index.html as a file gives a plain game.

Run after build_standalone.py:
    python tools/build_standalone.py
    python tools/build_pwa.py
"""
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME = ROOT / 'Alonar.html'
ICONS = ROOT / 'alonar-web' / 'icons'
OUT = ROOT / 'docs'   # GitHub Pages serves the site from main:/docs

HEAD = '''<title>Alonar</title>
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#22211d">
<meta name="description" content="Пошаговая пиксельная RPG: 8 классов, 14 земель, подземелья и лут.">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Alonar">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">'''

# Registers the worker and shows an install button where the browser offers one (Chrome, Edge, Samsung Internet).
TAIL = '''<button id="pwaInstall" hidden style="position:fixed;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:50;font:600 14px 'Pixelify Sans','PT Mono',monospace;background:#36332b;color:#f0e68c;border:1px solid #bdb76b;padding:8px 14px;cursor:pointer">📲 Установить игру</button>
<script>
if ('serviceWorker' in navigator && /^https?:$/.test(location.protocol)) {
  addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
}
(() => {
  let ev = null; const btn = document.getElementById('pwaInstall');
  addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); ev = e; btn.hidden = false; });
  btn.addEventListener('click', async () => { if (!ev) return; btn.hidden = true; ev.prompt(); await ev.userChoice; ev = null; });
  addEventListener('appinstalled', () => { btn.hidden = true; });
})();
</script>
'''

SW = '''// Offline cache for Alonar. The version changes with every build, so a new build replaces the old cache.
const CACHE = 'alonar-%(ver)s';
const CORE = %(core)s;
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k.startsWith('alonar-') && k !== CACHE).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  const req = e.request; if (req.method !== 'GET') return;
  const url = new URL(req.url);
  const fonts = url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com';
  if (url.origin !== location.origin && !fonts) return;
  // The page: try the network first so updates arrive, fall back to the cache offline.
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then((r) => { const copy = r.clone(); caches.open(CACHE).then((c) => c.put('index.html', copy)); return r; })
      .catch(() => caches.match('index.html')));
    return;
  }
  // Icons, manifest and fonts: cache first, then remember what the network returns.
  e.respondWith(caches.match(req).then((hit) => hit || fetch(req).then((r) => {
    if (r.ok || r.type === 'opaque') { const copy = r.clone(); caches.open(CACHE).then((c) => c.put(req, copy)); }
    return r;
  })));
});
'''


def main() -> None:
    html = GAME.read_text(encoding='utf-8')
    if html.count('<title>Alonar</title>') != 1:
        raise SystemExit('Alonar.html: <title> not found, run build_standalone.py first')
    html = html.replace('<title>Alonar</title>', HEAD, 1)
    end = html.rindex('</html>')
    html = html[:end] + TAIL + html[end:]

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'icons').mkdir(parents=True)
    for icon in ICONS.glob('*.png'):
        shutil.copy2(icon, OUT / 'icons' / icon.name)
    (OUT / 'index.html').write_text(html, encoding='utf-8')

    manifest = {
        'name': 'Alonar',
        'short_name': 'Alonar',
        'description': 'Пошаговая пиксельная RPG: 8 классов, 14 земель, подземелья и лут.',
        'lang': 'ru',
        'start_url': './',
        'scope': './',
        'display': 'standalone',
        'orientation': 'portrait',
        'background_color': '#22211d',
        'theme_color': '#22211d',
        'icons': [
            {'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
            {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'},
            {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
        ],
    }
    (OUT / 'manifest.webmanifest').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')

    core = ['./', 'index.html', 'manifest.webmanifest'] + [f'icons/{p.name}' for p in sorted(ICONS.glob('*.png'))]
    ver = hashlib.sha256(html.encode('utf-8')).hexdigest()[:10]
    (OUT / 'sw.js').write_text(SW % {'ver': ver, 'core': json.dumps(core)}, encoding='utf-8')
    size = sum(p.stat().st_size for p in OUT.rglob('*') if p.is_file()) // 1024
    print(f'Built docs/: {size} KB, cache version {ver}')


if __name__ == '__main__':
    main()
