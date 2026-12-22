# Chart for _posts/2027-01-23-avif-vs-webp-vs-jpeg-xl.md: median file size against a JPEG of the same SSIMULACRA2 score, encoder defaults.
# Usage: python chart_formats.py   (numbers from match.py in the image-format-benchmark repo)
import os, subprocess
from PIL import Image
from covers import CHROME, HERE
Q = [60, 75, 80, 85, 90]
SER = [('WebP', '#eb6834', [89, 92, 94, 96, 97]), ('AVIF', '#2a78d6', [74, 77, 79, 81, 83]), ('JPEG XL', '#1baf7a', [69, 73, 74, 74, 74])]
W, H = 1200, 600; X0, X1, Y0, Y1 = 110, 1000, 110, 480
X = lambda q: X0 + (q - 60) / 30 * (X1 - X0); Y = lambda v: Y1 - (v - 50) / 50 * (Y1 - Y0)
s = ''.join(f'<line x1="{X0}" x2="{X1}" y1="{Y(t):.0f}" y2="{Y(t):.0f}" stroke="{"#1d1d1f" if t == 100 else "#e6e3da"}" stroke-width="2"/><text x="{X0-12}" y="{Y(t)+8:.0f}" text-anchor="end" class="a">{t}%</text>' for t in (50, 60, 70, 80, 90, 100))
s += f'<text x="{X1+16}" y="{Y(100)-4:.0f}" class="b">JPEG 100%</text>'
s += ''.join(f'<text x="{X(q):.0f}" y="{Y1+34}" text-anchor="middle" class="a">JPEG {q}</text>' for q in Q)
for n, c, v in SER:
    s += f'<polyline points="{" ".join(f"{X(q):.0f},{Y(p):.1f}" for q, p in zip(Q, v))}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'
    s += ''.join(f'<circle cx="{X(q):.0f}" cy="{Y(p):.1f}" r="7" fill="{c}" stroke="#fbfaf6" stroke-width="2"/>' for q, p in zip(Q, v))
    s += f'<text x="{X1+16}" y="{Y(v[-1])+8:.0f}" class="b">{n} {v[-1]}%</text>'
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:30px;font-weight:700}}.a{{font-size:21px;font-weight:500;fill:#4a4842}}.b{{font-size:23px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="56" class="t">File size compared with a JPEG that scores the same</text>{s}<text x="40" y="{H-28}" class="s">Median of 65 photos, encoder defaults, matched on SSIMULACRA2. The scale starts at 50%. Source: ScriptXeno.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-formats.html'); png = os.path.join(out, 'chart-formats@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-formats.webp'), 'WEBP', quality=90)
