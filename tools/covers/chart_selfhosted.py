# Chart for _posts/2027-02-16-self-hosted-apps-no-longer-maintained.md: apps alive in April 2022 that have stopped since, by type.
# Usage: python chart_selfhosted.py <apps-2022.csv from the self-hosted-apps-survival repo>
import collections as C, csv, os, subprocess, sys
from PIL import Image
from covers import CHROME, HERE
NAME = {'Note-taking & Editors': 'Notes and editors', 'Pastebins': 'Pastebins', 'Money, Budgeting & Management': 'Money and budgeting', 'File Transfer - Single-click & Drag-n-drop Upload': 'Quick file sharing', 'Automation': 'Automation',
        'Communication - Custom Communication Systems': 'Chat and messaging', 'Communication - Social Networks and Forums': 'Forums and social', 'Feed Readers': 'Feed readers', 'Media Streaming - Audio Streaming': 'Music streaming', 'Content Management Systems (CMS)': 'Website builders (CMS)',
        'Software Development - IDE & Tools': 'Developer tools', 'Photo and Video Galleries': 'Photo galleries', 'E-commerce': 'Online shops', 'Miscellaneous': 'Miscellaneous', 'Software Development - Project Management': 'Code hosting and projects'}
n, d = C.Counter(), C.Counter()
for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
    if r['state'] == 'not on GitHub': continue
    stop = r['state'] not in ('active', 'moved')
    if stop and r['last_commit'] and r['last_commit'] < '2021-04-01': continue  # already quiet for a year when the list was made
    n[r['category']] += 1; d[r['category']] += stop
assert {k for k in n if n[k] >= 20} == set(NAME)
K = sorted(NAME, key=lambda k: -d[k] / n[k])
W, RH, T, X0, BW = 1200, 48, 92, 360, 1140; H = T + RH * len(K) + 58; s = ''
for i, k in enumerate(K):
    v = d[k] / n[k]; y = T + i * RH; w = v * BW; print(NAME[k], d[k], n[k], round(100 * v))
    s += f'<text x="40" y="{y+25}" class="b">{NAME[k]}</text><rect x="{X0}" y="{y}" width="{w:.1f}" height="34" rx="4" fill="#2a78d6"/><text x="{X0+w+12:.1f}" y="{y+25}" class="v">{100*v:.0f}%</text><text x="{X0+w+74:.1f}" y="{y+25}" class="s">{d[k]} of {n[k]}</text>'
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:32px;font-weight:700}}.b{{font-size:24px;font-weight:500}}.v{{font-size:25px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="54" class="t">Self-hosted apps that stopped between April 2022 and December 2026</text>{s}<text x="40" y="{H-20}" class="s">Apps still being worked on in April 2022, types with 20 or more. Source: ScriptXeno.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-selfhosted.html'); png = os.path.join(out, 'chart-selfhosted@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-selfhosted.webp'), 'WEBP', quality=90); print(W, H)
