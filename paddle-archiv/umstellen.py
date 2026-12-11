#!/usr/bin/env python3
"""Kauf-Buttons zwischen Shopify und Paddle umschalten.

Jeder Kaufen-Button traegt beide Ziele:
  href="https://shop.sancruzo.com/cart/<ID>:1"   (Shopify)
  data-paddle-price="pri_..."                  (Paddle)

Aufruf aus dem Repo-Ordner:
  python3 paddle-archiv/umstellen.py paddle    -> alle Buttons auf /checkout.html?price=pri_...
  python3 paddle-archiv/umstellen.py shopify   -> alle Buttons zurueck auf den Shopify-Warenkorb
  python3 paddle-archiv/umstellen.py status    -> nur anzeigen, was wohin zeigt

Beim Umschalten auf Paddle wird paddle.js auf den Seiten vorgeladen, beim
Umschalten auf Shopify wird das wieder entfernt. Die Zuordnung Shopify <-> Paddle
steht in produkte.json.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRODUKTE = json.loads((Path(__file__).parent / 'produkte.json').read_text(encoding='utf-8'))
SHOP = {p['paddle_price']: p['shopify_variant'] for p in PRODUKTE}
PRELOAD = '    <link rel="preload" href="https://cdn.paddle.com/paddle/v2/paddle.js" as="script">\n'

def seiten():
    for f in sorted(ROOT.rglob('*.html')):
        if 'paddle-archiv' in f.parts or 'confirmation' in f.name:
            continue
        s = f.read_text(encoding='utf-8')
        if 'data-paddle-price=' in s:
            yield f, s

def main(ziel):
    a_tag = re.compile(r'<a\b[^>]*\bdata-paddle-price="(pri_\w+)"[^>]*>')
    for f, s in seiten():
        def tausch(m):
            tag, pri = m.group(0), m.group(1)
            neu = (f'/checkout.html?price={pri}' if ziel == 'paddle'
                   else f'https://shop.sancruzo.com/cart/{SHOP[pri]}:1')
            return re.sub(r'href="[^"]*"', f'href="{neu}"', tag, count=1)
        if ziel == 'status':
            for m in a_tag.finditer(s):
                href = re.search(r'href="([^"]*)"', m.group(0)).group(1)
                print(f'{f.relative_to(ROOT)}: {m.group(1)} -> {href}')
            continue
        n = s
        n = a_tag.sub(tausch, n)
        if ziel == 'paddle' and 'cdn.paddle.com' not in n:
            i = n.index('</title>') + len('</title>\n')
            n = n[:i] + PRELOAD + n[i:]
        if ziel == 'shopify':
            n = n.replace(PRELOAD, '')
        if n != s:
            f.write_text(n, encoding='utf-8')
            print('umgestellt:', f.relative_to(ROOT))

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('paddle', 'shopify', 'status'):
        sys.exit(__doc__)
    main(sys.argv[1])
