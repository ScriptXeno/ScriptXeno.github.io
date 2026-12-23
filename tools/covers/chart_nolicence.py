# Chart for _posts/2027-02-14-hugging-face-no-license.md: share of models with weights that state no licence, by downloads in the last 30 days.
# Usage: python chart_nolicence.py <no-licence-by-downloads.csv from the huggingface-model-census repo>
import csv, os, subprocess, sys
from PIL import Image
from covers import CHROME, HERE
R = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
W, RH, T, X0, BW = 1200, 70, 96, 300, 1050; H = T + RH * len(R) + 62; s = ''
for i, r in enumerate(R):
    v = int(r['no_licence']) / int(r['models_with_weights']); y = T + i * RH; w = v * BW
    s += f'<text x="40" y="{y+34}" class="b">{r["downloads_30_days"]}</text><rect x="{X0}" y="{y}" width="{w:.1f}" height="50" rx="4" fill="#eb6834"/><text x="{X0+w+14:.1f}" y="{y+34}" class="v">{100*v:.0f}%</text>'
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:32px;font-weight:700}}.b{{font-size:24px;font-weight:500}}.v{{font-size:25px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="54" class="t">Models with no license, by downloads in the last 30 days</text>{s}<text x="40" y="{H-20}" class="s">2,627,170 Hugging Face models with weights, 18 December 2026. Source: ScriptXeno.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-nolicence.html'); png = os.path.join(out, 'chart-nolicence@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-nolicence.webp'), 'WEBP', quality=90); print(W, H)
