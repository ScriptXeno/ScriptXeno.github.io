# Chart for _posts/2026-12-30-github-readme-stats-not-working.md: profiles using each shared widget service, working or dead on 23 Dec 2026.
# Usage: python chart_widgets.py <services.csv from the github-profile-readmes repo>
import csv, os, subprocess, sys
from PIL import Image
from covers import CHROME, HERE
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if int(r['profiles']) >= 40 and r['service'] != 'img.shields.io']
R.sort(key=lambda r: -int(r['profiles']))
W, RH, T = 1200, 38, 130; H = T + RH * len(R) + 60; X0 = 470; mx = int(R[0]['profiles']); X = lambda v: int(v) / mx * 560
DEAD, OK = '#eb6834', '#2a78d6'
s = ''
for i, r in enumerate(R):
    y = T + i * RH; d = r['working'] == '0'; w = X(r['profiles'])
    s += f'<text x="{X0-14}" y="{y+24}" text-anchor="end" class="a">{r["service"]}</text><path d="M{X0} {y+4}h{w-4:.1f}q4 0 4 4v20q0 4 -4 4H{X0}z" fill="{DEAD if d else OK}"/><text x="{X0+w+10:.0f}" y="{y+25}" class="b">{int(r["profiles"]):,}{" dead" if d else ""}</text>'
s += f'<rect x="{X0}" y="82" width="22" height="22" rx="4" fill="{OK}"/><text x="{X0+32}" y="101" class="a">Working</text><rect x="{X0+150}" y="82" width="22" height="22" rx="4" fill="{DEAD}"/><text x="{X0+182}" y="101" class="a">Dead for everyone tested</text>'
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:30px;font-weight:700}}.a{{font-size:20px;font-weight:500;fill:#4a4842}}.b{{font-size:21px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="52" class="t">Popular profiles using each README widget service</text>{s}<text x="40" y="{H-22}" class="s">4,675 profile READMEs of GitHub’s most-followed users, tested 23 December 2026. Source: ScriptXeno.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-widgets.html'); png = os.path.join(out, 'chart-widgets@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-widgets.webp'), 'WEBP', quality=90); print(W, H, len(R))
