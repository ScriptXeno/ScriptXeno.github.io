# Chart for _posts/2027-02-02-dmarc-adoption-top-1-million-domains.md: strongest DMARC policy by cumulative Tranco tier.
# Ordered levels, so one hue dark to light plus a neutral for "no usable record". Figures: cuts.py on the census rows.
import os, subprocess
from PIL import Image
from covers import CHROME, HERE
W, H = 1200, 620
T = [('Top 1,000', 996, 440, 181, 114), ('Top 10,000', 9932, 3227, 1971, 1609), ('Top 100,000', 99186, 22621, 17573, 20835), ('Top 1 million', 975320, 121862, 125119, 239986)]
C = ['#0d366b', '#2a78d6', '#9ec5f4', '#e6e3da']; TXT = ['#fff', '#fff', '#1d1d1f', '#1d1d1f']
L = ['p=reject', 'p=quarantine', 'p=none', 'no usable record']
X0, FULL = 210, 930
s = ''.join(f'<rect x="{x}" y="92" width="22" height="22" rx="4" fill="{c}"/><text x="{x+32}" y="111" class="a">{l}</text>' for x, c, l in zip((210, 380, 600, 750), C, L))
for i, (name, n, *v) in enumerate(T):
    v.append(n - sum(v)); x, y = X0, 150 + i * 98
    s += f'<text x="190" y="{y+42}" text-anchor="end" class="b">{name}</text>'
    for c, t, k in zip(C, TXT, v):
        w = FULL * k / n
        s += f'<rect x="{x:.1f}" y="{y}" width="{w-2:.1f}" height="64" rx="4" fill="{c}"/><text x="{x+w/2:.1f}" y="{y+41}" text-anchor="middle" class="v" style="fill:{t}">{100*k/n:.1f}%</text>'
        x += w
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:30px;font-weight:700}}.a,.b{{font-size:22px;font-weight:500}}.v{{font-size:22px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="60" y="58" class="t">DMARC policy by popularity of the domain</text>{s}
<text x="60" y="588" class="s">Tiers are cumulative. Tranco list 29479, DNS read 20 to 22 December 2026. Source: ScriptXeno.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-dmarc.html'); png = os.path.join(out, 'chart-dmarc@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-dmarc.webp'), 'WEBP', quality=90)
