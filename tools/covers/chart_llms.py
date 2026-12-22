# Chart for _posts/2027-02-10-llms-txt-adoption-developer-sites.md: share of sites with a real /llms.txt at the root.
# Usage: python chart_llms.py <sites.csv from the llms-txt-developer-sites repo>
import csv, os, subprocess, sys
from PIL import Image
from covers import CHROME, HERE
S = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['host_type'] == 'own domain' and r['llms_txt'] in ('root', 'folder', 'no')]
def share(eco): v = [r for r in S if eco in r['ecosystems'].split('+')]; return 100 * sum(r['llms_txt'] == 'root' for r in v) / len(v)
R = [('Sites of top npm packages', share('npm'), 1), ('Sites of top PyPI packages', share('pypi'), 1), ('Ahrefs Web Analytics customers', 28, 0), ('Top 100,000 domains that answered', 11.4, 0)]
assert [round(r[1], 1) for r in R[:2]] == [40.6, 31.7]
W, RH, T, X0 = 1200, 82, 150, 430; H = T + RH * len(R) + 80; MINE, REST = '#2a78d6', '#eb6834'
s = f'<rect x="40" y="88" width="22" height="22" rx="4" fill="{MINE}"/><text x="72" y="106" class="a">This study</text><rect x="220" y="88" width="22" height="22" rx="4" fill="{REST}"/><text x="252" y="106" class="a">Published by others</text>'
for i, (n, v, m) in enumerate(R):
    y = T + i * RH; w = v / 45 * 660
    s += f'<text x="{X0-16}" y="{y+36}" text-anchor="end" class="a">{n}</text><path d="M{X0} {y+6}h{w-4:.1f}q4 0 4 4v40q0 4 -4 4H{X0}z" fill="{MINE if m else REST}"/><text x="{X0+w+14:.0f}" y="{y+39}" class="b">{v:.0f}%</text>'
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:32px;font-weight:700}}.a{{font-size:22px;font-weight:500;fill:#4a4842}}.b{{font-size:28px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="54" class="t">Sites with an llms.txt at the root of the domain</text>{s}<text x="40" y="{H-24}" class="s">Sources: ScriptXeno, December 2026; Ahrefs, May 2026; SEOmator, September 2026. Samples differ.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-llms.html'); png = os.path.join(out, 'chart-llms@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-llms.webp'), 'WEBP', quality=90); print(W, H, R)
