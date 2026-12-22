# Chart for _posts/2027-01-19-npm-vs-pypi-every-package.md: new packages per month, Jan 2024 - Nov 2026,
# npm and PyPI as two panels with their own y scales (npm is ~4x PyPI). December 2026 left out (snapshot 14 Dec).
# Usage: python chart_registries.py <dir with npm_months.csv and pypi_months.csv>
import csv, os, subprocess, sys
from PIL import Image
from covers import CHROME, HERE

d = sys.argv[1]
rd = lambda f: [(r['month'], int(r['n'])) for r in csv.DictReader(open(os.path.join(d, f))) if r['month'] < '2026-12']
npm, py = rd('npm_months.csv'), rd('pypi_months.csv')
W, H = 1200, 700


def panel(x0, w, data, top, color, title, ticks, notes):
    y0, y1 = 110, 590
    n = len(data)
    X = lambda i: x0 + i * w / (n - 1)
    Y = lambda v: y1 - v / top * (y1 - y0)
    s = [f'<text x="{x0}" y="70" class="t">{title}</text>']
    for t in ticks:
        s.append(f'<line x1="{x0}" x2="{x0 + w}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" class="g"/>'
                 f'<text x="{x0 - 10}" y="{Y(t) + 8:.1f}" text-anchor="end" class="a">{f"{t // 1000}k" if t else "0"}</text>')
    for i, (m, _) in enumerate(data):
        if m.endswith('-01'):
            s.append(f'<text x="{X(i):.1f}" y="626" class="a">{m[:4]}</text>')
    pts = ' '.join(f'{X(i):.1f},{Y(v):.1f}' for i, (_, v) in enumerate(data))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="4" stroke-linejoin="round"/>')
    for m, label, dx, dy in notes:
        i = [k for k, (mm, _) in enumerate(data) if mm == m][0]
        s.append(f'<circle cx="{X(i):.1f}" cy="{Y(data[i][1]):.1f}" r="6" fill="{color}"/>'
                 f'<text x="{X(i) + dx:.1f}" y="{Y(data[i][1]) + dy:.1f}" class="n">{label}</text>')
    return ''.join(s)


html = f'''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}
text{{font-family:Archivo;fill:#1d1d1f}}.g{{stroke:#e6e3da;stroke-width:2}}.a{{font-size:22px;font-weight:500;fill:#4a4842}}
.t{{font-size:28px;font-weight:700}}.n{{font-size:20px;font-weight:500;fill:#4a4842}}.s{{font-size:20px;font-weight:500;fill:#6b6960}}</style></head>
<body><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;inset:0">
{panel(110, 460, npm, 160000, '#c0392b', 'npm: new packages a month', [0, 40000, 80000, 120000, 160000],
       [('2024-05', 'tea.xyz token farming', 14, 4), ('2025-11', 'IndonesianFoods', -150, -16)])}
{panel(700, 460, py, 32000, '#2c5fa8', 'PyPI: new projects a month', [0, 8000, 16000, 24000, 32000], [('2026-11', '26,796', -70, -18)])}
<text x="110" y="672" class="s">Packages still live on 14 Dec 2026, by month first published. Source: ScriptXeno registry census.</text>
</svg></body></html>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-registries.html'); png = os.path.join(out, 'chart-registries@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}',
                '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-registries.webp'), 'WEBP', quality=90)
print('rendered chart-registries')
