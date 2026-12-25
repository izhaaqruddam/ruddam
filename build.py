"""
Ruddam website build script.

  python build.py          -> optimise images into img/ and assemble dist/ (upload dist/ to your host)

What it does
  1. Converts every artwork in assets/ to WebP in three sizes:
       -x.webp  big / sharp screens (full quality)   -l.webp  normal desktop   -s.webp  phones / slow connections
  2. Makes the favicon, the share-preview image (img/og.jpg), the paper texture and paper grain.
  3. Copies index.html, img/, fonts/, js/ (and assets/reels if present) into dist/.

Re-run it whenever you replace or add an image in assets/.
Needs: pip install pillow
"""
import os, re, json, shutil, hashlib
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).parent
SRC, OUT, DIST = ROOT / 'assets', ROOT / 'img', ROOT / 'dist'
SKIP = {'originals', 'anchors', 'reels'}

# kind -> {tier: (max size, how it's measured, WebP quality)}; size is the longest side for props,
# width for backgrounds, height for figures. Never upscaled: a tier is at most the source's own size.
#   x  big / high-resolution screens on fast connections: full source resolution, near-lossless
#   l  normal laptops and desktops
#   s  phones and lite mode (kept light on purpose)
# To make x sharper still, replace the files in assets/ with upscaled versions (e.g. 2x/4K); nothing else changes.
RULES = {
    'bg':   {'x': (3840, 'w', 90), 'l': (1920, 'w', 84), 's': (1000, 'w', 74)},
    'fig':  {'x': (2160, 'h', 92), 'l': (1150, 'h', 86), 's': (640, 'h', 80)},
    'prop': {'x': (1400, 'max', 92), 'l': (900, 'max', 86), 's': (380, 'max', 80)},
}

def kind_of(p: Path):
    n = p.stem
    if p.parent.name == 'brand' or p.parent.name == 'textures':
        return None
    if n in ('bg', 'scene', 'cosmos'):
        return 'bg'
    if n.startswith(('prop-', 'ring-')):
        return 'prop'
    if n in ('figure', 'left', 'right', 'salahuddin'):
        return 'fig'
    return None

def fit(im, size, mode):
    w, h = im.size
    k = {'w': size / w, 'h': size / h, 'max': size / max(w, h)}[mode]
    if k >= 1:
        return im
    return im.resize((round(w * k), round(h * k)), Image.LANCZOS)

def save_webp(im, path, q):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, 'WEBP', quality=q, method=6)
    return path.stat().st_size

def main():
    total_in = total_out = 0
    for p in sorted(SRC.rglob('*')):
        if not p.is_file() or p.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
            continue
        if SKIP & set(p.relative_to(SRC).parts):
            continue
        k = kind_of(p)
        if not k:
            continue
        im = Image.open(p)
        im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
        rel = p.relative_to(SRC).with_suffix('')
        total_in += p.stat().st_size
        kb = {t: save_webp(fit(im, sz, mode), OUT / f'{rel}-{t}.webp', q) / 1024 for t, (sz, mode, q) in RULES[k].items()}
        total_out += kb['l'] * 1024
        print(f'{str(rel):28s} {im.size[0]:4d}x{im.size[1]:<4d} {p.stat().st_size/1024:6.0f} KB  ->  '
              f'X {kb["x"]:4.0f} KB   L {kb["l"]:4.0f} KB   S {kb["s"]:3.0f} KB')

    # reel covers (already small, 9:16)
    for c in sorted((SRC / 'reels').glob('cover-*.jpg')):
        save_webp(Image.open(c).convert('RGB'), OUT / 'reels' / f'{c.stem}.webp', 82)

    # paper texture (one size, tiles)
    # shown as 1100px tiles, so keep it bigger than that (sharp on high-resolution laptops too)
    tex = Image.open(SRC / 'textures' / 'paper.jpg').convert('RGB').resize((1650, 1650), Image.LANCZOS)
    save_webp(tex, OUT / 'textures' / 'paper.webp', 78)
    # paper grain: a 220px tile of faint brown speckles, layered over the paper in CSS.
    # Replaces a live SVG noise filter + multiply blend that phones had to redraw while scrolling.
    from PIL import ImageFilter
    n = Image.effect_noise((220, 220), 64).filter(ImageFilter.GaussianBlur(.6))
    alpha = n.point(lambda v: round(max(0, min(255, v)) / 255 * 10))   # 0..10 of 255: very faint, like before
    grain = Image.new('RGBA', (220, 220), (83, 67, 44, 0))
    grain.putalpha(alpha)
    grain.save(OUT / 'textures' / 'grain.webp', 'WEBP', lossless=True, method=6)
    # logo (transparent) + favicons
    logo = Image.open(SRC / 'brand' / 'logo.png').convert('RGBA')
    save_webp(fit(logo, 200, 'h'), OUT / 'brand' / 'logo.webp', 88)
    red = Image.open(SRC / 'brand' / 'logo-red.png').convert('RGB')
    for s in (32, 180, 512):
        red.resize((s, s), Image.LANCZOS).save(OUT / 'brand' / f'icon-{s}.png', optimize=True)
    # /favicon.ico: browsers ask for it on their own; without it they keep an old cached one (e.g. the registrar's)
    red.resize((256, 256), Image.LANCZOS).save(OUT / 'brand' / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
    # share preview 1200x630: hero landscape + logo
    sc = Image.open(SRC / 'hero' / 'scene.jpg').convert('RGB')
    w, h = sc.size
    t = h * 1200 / 630
    sc = sc.crop((0, 0, w, min(h, round(w * 630 / 1200)))).resize((1200, 630), Image.LANCZOS)
    lg = fit(logo, 300, 'h')
    sc.paste(lg, ((1200 - lg.width) // 2, (630 - lg.height) // 2), lg)
    sc.save(OUT / 'og.jpg', quality=84)

    print(f'\nArtwork: {total_in/1048576:.1f} MB  ->  {total_out/1048576:.1f} MB (desktop set)')

    # assemble dist/
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    html = (ROOT / 'index.html').read_text(encoding='utf-8')

    # Fingerprinted file names: img/hero/scene-l.webp -> img/hero/scene-l.3f9a1c2e.webp
    # The name changes whenever the file's content changes, so the host can tell browsers to cache
    # img/, fonts/ and js/ forever without anyone ever seeing an old picture after a rebuild.
    # The share image and favicons keep fixed names at the top level (other sites link to them).
    FIXED = {'img/og.jpg': 'og.jpg', 'img/brand/favicon.ico': 'favicon.ico', 'img/brand/icon-32.png': 'icon-32.png',
             'img/brand/icon-180.png': 'icon-180.png', 'img/brand/icon-512.png': 'icon-512.png'}
    renamed = {}
    for d in ('img', 'fonts', 'js'):
        for f in sorted((ROOT / d).rglob('*')) if (ROOT / d).exists() else []:
            if not f.is_file():
                continue
            rel = f.relative_to(ROOT).as_posix()
            if rel in FIXED:
                dest = FIXED[rel]
            else:
                dest = f'{f.parent.relative_to(ROOT).as_posix()}/{f.stem}.{hashlib.sha1(f.read_bytes()).hexdigest()[:8]}{f.suffix}'
                renamed[rel] = dest
            (DIST / dest).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, DIST / dest)
    # point the page at the new names: fixed links in the HTML/CSS ...
    for old, new in FIXED.items():
        html = html.replace(old, new)   # also catches full links like https://yourdomain.com/img/og.jpg
    # icon links get ?v=<fingerprint> so browsers drop a stale cached tab icon whenever the logo changes
    for old, new in FIXED.items():
        if 'icon' in new:
            v = hashlib.sha1((ROOT / old).read_bytes()).hexdigest()[:8]
            html = html.replace(f'href="{new}"', f'href="/{new}?v={v}"')
    for old, new in renamed.items():
        html = re.sub(r'(?<=["\'(])' + re.escape(old) + r'(?=["\')])', new, html)
    # ... and the images the page's script picks at run time (desktop or phone size)
    lookup = {k: v for k, v in renamed.items() if k.startswith('img/')}
    # (placed first in <head> so the early size-picking script can already use it)
    html = html.replace('<head>', f'<head>\n<script>window.__ASSETS={json.dumps(lookup, separators=(",", ":"))}</script>', 1)
    (DIST / 'index.html').write_text(html, encoding='utf-8')

    # SEO pages: pages/<path>/index.html -> dist/<path>/index.html. They share pages/_partials/
    # (CSS, header, footer, call-to-action) and link files with absolute paths (/fonts/..., /img/...).
    PAGES = ROOT / 'pages'
    part = lambda n: (PAGES / '_partials' / n).read_text(encoding='utf-8')
    for src in sorted(PAGES.rglob('index.html')) if PAGES.exists() else []:
        if '_partials' in src.parts:
            continue
        page = (src.read_text(encoding='utf-8')
                .replace('<!--PAGE_CSS-->', part('pages.css')).replace('<!--HEADER-->', part('header.html'))
                .replace('<!--FOOTER-->', part('footer.html')).replace('<!--CTA-->', part('cta.html')))
        for old, new in FIXED.items():
            page = page.replace(old, new)
        for old, new in renamed.items():
            page = page.replace('/' + old, '/' + new)
        out = DIST / src.parent.relative_to(PAGES) / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding='utf-8')
    # robots.txt, sitemap.xml, llms.txt at the top of the site
    for f in sorted((ROOT / 'seo').glob('*')) if (ROOT / 'seo').exists() else []:
        shutil.copy2(f, DIST / f.name)

    if (SRC / 'reels').exists() and any((SRC / 'reels').iterdir()):
        shutil.copytree(SRC / 'reels', DIST / 'assets' / 'reels')
    (DIST / '_headers').write_text(
        '/img/*\n  Cache-Control: public, max-age=31536000, immutable\n'
        '/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n'
        '/js/*\n  Cache-Control: public, max-age=31536000, immutable\n'
        '/\n  Cache-Control: public, max-age=0, must-revalidate\n'
        '/index.html\n  Cache-Control: public, max-age=0, must-revalidate\n')
    size = sum(f.stat().st_size for f in DIST.rglob('*') if f.is_file())
    print(f'dist/ ready: {size/1048576:.1f} MB total (upload this folder)')

if __name__ == '__main__':
    main()
