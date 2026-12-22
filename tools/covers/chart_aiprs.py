# Chart for _posts/2027-02-06-ai-pull-requests-github-statistics.md: share of public pull requests with any AI agent mark, one full week a month.
# Usage: python chart_aiprs.py <monthly.json from the ai-pull-requests study>
import json, os, subprocess, sys
from datetime import date
from PIL import Image
from covers import CHROME, HERE
D = {k: v for k, v in json.load(open(sys.argv[1])).items() if k != '2026-12-14'}
P = sorted((date.fromisoformat(k), 100 * v['any'] / v['all']) for k, v in D.items())
assert len(P) == 24
W, H = 1200, 640
X0, X1, Y0, Y1, TOP = 100, 1090, 110, 540, 35
d0, d1 = P[0][0], P[-1][0]
X = lambda d: X0 + (d - d0).days * (X1 - X0) / (d1 - d0).days; Y = lambda v: Y1 - v / TOP * (Y1 - Y0)
s = ''.join(f'<line x1="{X0}" x2="{X1}" y1="{Y(t):.0f}" y2="{Y(t):.0f}" stroke="#e6e3da" stroke-width="2"/><text x="{X0-12}" y="{Y(t)+8:.0f}" text-anchor="end" class="a">{t}%</text>' for t in (0, 10, 20, 30))
s += ''.join(f'<text x="{X(d):.0f}" y="{Y1+36}" text-anchor="{"start" if d == d0 else "end" if d == d1 else "middle"}" class="a">{d:%b %Y}</text>' for i, (d, _) in enumerate(P) if i in (0, 6, 12, 18, 23))
s += f'<polyline points="{" ".join(f"{X(d):.1f},{Y(v):.1f}" for d, v in P)}" fill="none" stroke="#eb6834" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
peak = max(P, key=lambda p: p[1])
for d, v, a, dx, dy in ((*peak, 'end', -14, -10), (*P[-1], 'start', 14, 8)):
    s += f'<circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="7" fill="#eb6834" stroke="#fbfaf6" stroke-width="2"/><text x="{X(d)+dx:.0f}" y="{Y(v)+dy:.0f}" text-anchor="{a}" class="b">{v:.1f}%</text>'
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:30px;font-weight:700}}.a{{font-size:21px;font-weight:500;fill:#4a4842}}.b{{font-size:24px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="58" class="t">Public GitHub pull requests that carry an AI agent's mark</text>{s}<text x="40" y="616" class="s">One full week a month. Mark: an agent's text or link, branch name or app account. Source: ScriptXeno, GitHub search.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-aiprs.html'); png = os.path.join(out, 'chart-aiprs@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-aiprs.webp'), 'WEBP', quality=90)
print([f'{d} {v:.1f}' for d, v in P])
