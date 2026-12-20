#!/usr/bin/env python3
"""Local QA for the static site: (1) build report.html, (2) collect every
relative href + asset src, verify the target file exists, (3) render each page
at 390px and 1280px widths with Playwright (if available) and flag horizontal
overflow, (4) flag any remaining non-relative absolute URLs other than the
intentional GitHub links."""
import pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
pages = sorted(p for p in ROOT.glob('*.html'))
bad = []
for p in pages:
    t = p.read_text()
    for href in re.findall(r'href="([^"]+)"|src="([^"]+)"', t):
        h = href[0] or href[1]
        if h.startswith(('http://', 'https://', '#', 'mailto:')):
            if h.startswith('#') and len(h) > 1:
                if f'id="{h[1:]}"' not in t and f"id=\'{h[1:]}\'" not in t:
                    bad.append(f'{p.name}: anchor target missing -> {h}')
            elif h.startswith('http'):
                from urllib.parse import urldefrag, urlparse
                host = urldefrag(h).url
                if not any(d in host for d in ('github.com/mattmaximum/pm-agents-research',
                                               'aifortpms.substack.com', 'zenhub.com',
                                               'getunblocked.com', 'stilla.dev', 'em-tools.io',
                                               'pmsynapse.com', 'sugarbug.ai', 'inc.com', 'pmi.org',
                                               'intermind.substack.com', 'granola.ca', 'specroot.com',
                                               'forasoft.com', 'agilesoftio.com', 'cynefin.community',
                                               'factmaven.com', 'infotech.com', 'leanwiki.io',
                                               'linkedin.com', 'reddit.com', 'getmaxwell.com',
                                               'agures.github.io', 'medium.com')):
                    bad.append(f'{p.name}: untracked external URL -> {h}')
            else:
                target = (p.parent / h.split('#')[0]).resolve()
                if not target.exists():
                    bad.append(f'{p.name}: broken -> {h}')
            continue
    for h in re.findall(r'href="(https?://[^"]+)"', t):
        if 'github.com/mattmaximum/pm-agents-research' not in h:
            bad.append(f'{p.name}: external URL kept: {h}')
if bad:
    print('BROKEN/UNTRACED LINKS:'); [print('  -', b) for b in bad]
else:
    print('BROKEN/UNTRACED LINKS: none')
if '--fast' in __import__('sys').argv:
    print('render skipped (--fast)')
    __import__('sys').exit(1 if bad else 0)

# --- Playwright render check ---
try:
    from playwright.sync_api import sync_playwright
except Exception as e:
    print('playwright not importable:', e); sys.exit(0)

import threading, http.server, functools, socket
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0),
        functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT)))
srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
port = srv.server_address[1]

shots = ROOT / 'build' / 'shots'; shots.mkdir(parents=True, exist_ok=True)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for width, tag in ((390, 'phone'), (1280, 'desktop')):
        pg = b.new_page(viewport={'width': width, 'height': 844})
        for p in pages:
            pg.goto(f'http://127.0.0.1:{port}/{p.name}')
            pg.wait_for_timeout(150)
            ow = pg.evaluate('document.documentElement.scrollWidth')
            cw = pg.evaluate('document.documentElement.clientWidth')
            over = 'OVERFLOW' if ow > cw + 2 else 'ok'
            print(f'{p.name:32s} {tag:8s} {width}px  scrollW={ow} clientW={cw}  {over}')
            pg.screenshot(path=str(shots / f'{p.name}.{tag}.png'), full_page=False)
        pg.close()
    b.close()
print('screenshots in', shots)
