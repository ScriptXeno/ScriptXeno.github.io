# Chart for _posts/2027-02-08-most-popular-ollama-models.md: Qwen's and Meta's share of the pulls added between library readings.
# Usage: python chart_ollama.py <folder holding summarize.py and pulls.csv from the ollama-library-pulls repo>
import os, subprocess, sys
from PIL import Image
from covers import CHROME, HERE
sys.path.insert(0, sys.argv[1])
from summarize import D, shares
P = [(b, shares(a, b)[1]) for a, b in zip(D, D[1:])]
assert len(P) == 13
W, H = 1200, 640
X0, X1, Y0, Y1, TOP = 100, 1010, 110, 540, 55
d0, d1 = P[0][0], P[-1][0]
X = lambda d: X0 + (d - d0).days * (X1 - X0) / (d1 - d0).days; Y = lambda v: Y1 - v / TOP * (Y1 - Y0)
s = ''.join(f'<line x1="{X0}" x2="{X1}" y1="{Y(t):.0f}" y2="{Y(t):.0f}" stroke="#e6e3da" stroke-width="2"/><text x="{X0-12}" y="{Y(t)+8:.0f}" text-anchor="end" class="a">{t}%</text>' for t in (0, 10, 20, 30, 40, 50))
s += ''.join(f'<text x="{X(d):.0f}" y="{Y1+36}" text-anchor="{"start" if i == 0 else "end" if i == 12 else "middle"}" class="a">{d:%b %Y}</text>' for i, (d, _) in enumerate(P) if i in (0, 3, 6, 9, 12))
for k, c in (('Meta', '#2a78d6'), ('Qwen', '#eb6834')):
    s += f'<polyline points="{" ".join(f"{X(d):.1f},{Y(v[k]):.1f}" for d, v in P)}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
    d, v = P[-1]
    s += f'<circle cx="{X(d):.1f}" cy="{Y(v[k]):.1f}" r="7" fill="{c}" stroke="#fbfaf6" stroke-width="2"/><text x="{X(d)+16:.0f}" y="{Y(v[k])+8:.0f}" class="b">{k} {v[k]:.0f}%</text>'
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:30px;font-weight:700}}.a{{font-size:21px;font-weight:500;fill:#4a4842}}.b{{font-size:24px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="58" class="t">Share of new Ollama pulls, by who made the model</text>{s}<text x="40" y="616" class="s">Pulls added since the reading before, about a month apart. Source: ScriptXeno, ollama.com/library, Internet Archive copies.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-ollama.html'); png = os.path.join(out, 'chart-ollama@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-ollama.webp'), 'WEBP', quality=90)
