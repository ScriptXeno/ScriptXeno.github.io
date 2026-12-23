# Chart for _posts/2027-02-12-are-hugging-face-models-safe.md: share of models with weights that ship pickle, by the year the repo was made.
# Usage: python chart_pickle.py <by-year.csv from the huggingface-model-census repo>
import csv, os, subprocess, sys
from PIL import Image
from covers import CHROME, HERE
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['created'].isdigit()]
W, RH, T, X0, BW = 1200, 74, 158, 130, 1020; H = T + RH * len(R) + 70; C = ('#eb6834', '#f6b99a', '#d9d6cb')
s = ''.join(f'<rect x="{x}" y="88" width="22" height="22" rx="4" fill="{c}"/><text x="{x+32}" y="106" class="a">{l}</text>' for x, c, l in ((40, C[0], 'Only pickle'), (220, C[1], 'Pickle plus another format'), (550, C[2], 'No pickle')))
for i, r in enumerate(R):
    n = int(r['models_with_weights']); y = T + i * RH; x = X0; a = int(r['only_pickle']) / n; b = int(r['pickle_and_another_format']) / n
    s += f'<text x="40" y="{y+36}" class="b">{r["created"]}</text>'
    for v, c in ((a, C[0]), (b, C[1]), (1 - a - b, C[2])):
        w = v * BW; s += f'<rect x="{x:.1f}" y="{y}" width="{w-2:.1f}" height="54" fill="{c}"/>'
        if v > .05: s += f'<text x="{x+12:.1f}" y="{y+36}" class="v">{100*v:.0f}%</text>'
        x += w
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:32px;font-weight:700}}.a{{font-size:22px;font-weight:500;fill:#4a4842}}.b{{font-size:26px;font-weight:700}}.v{{font-size:23px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="54" class="t">Hugging Face models by the year they were uploaded</text>{s}<text x="40" y="{H-22}" class="s">Models with weights, 18 December 2026, without the 99,048 BlockAssist uploads. Source: ScriptXeno.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-pickle.html'); png = os.path.join(out, 'chart-pickle@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-pickle.webp'), 'WEBP', quality=90); print(W, H)
