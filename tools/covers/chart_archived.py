# Chart for _posts/2027-02-18-npm-pypi-packages-no-longer-maintained.md: does the registry say an archived package is archived?
# Usage: python chart_archived.py <summary.csv from the archived-packages repo>
import csv, os, subprocess, sys
from PIL import Image
from covers import CHROME, HERE
D = {r['registry']: r for r in csv.DictReader(open(sys.argv[1])) if r['rank_from'] == '1' and r['rank_to'] == '15000'}
W, H, X0, BW = 1200, 430, 150, 1000; s = ''
for i, (k, n) in enumerate((('npm', 'npm'), ('pypi', 'PyPI'))):
    t = int(D[k]['archived_and_not_moved']); q = int(D[k]['not_moved_and_not_flagged']); y = 160 + i * 110; a = q / t * BW; print(n, q, t, round(100 * q / t))
    s += (f'<text x="40" y="{y+48}" class="b">{n}</text><rect x="{X0}" y="{y}" width="{a-1:.1f}" height="76" rx="4" fill="#eb6834"/><rect x="{X0+a+1:.1f}" y="{y}" width="{BW-a-1:.1f}" height="76" rx="4" fill="#2a78d6"/>'
          f'<text x="{X0+18}" y="{y+49}" class="v">{q} ({100*q/t:.0f}%)</text><text x="{X0+a+16:.1f}" y="{y+49}" class="w">{t-q}</text>')
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:32px;font-weight:700}}.b{{font-size:28px;font-weight:700}}.v{{font-size:28px;font-weight:700;fill:#1d1d1f}}.w{{font-size:28px;font-weight:700;fill:#fff}}.s{{font-size:20px;font-weight:500;fill:#5b5950}}.k{{font-size:22px;font-weight:500}}</style>
<svg width="{W}" height="{H}"><text x="40" y="54" class="t">Most archived packages don't say so where you install them</text>
<rect x="40" y="88" width="22" height="22" rx="4" fill="#eb6834"/><text x="72" y="107" class="k">Nothing on npm or PyPI</text><rect x="350" y="88" width="22" height="22" rx="4" fill="#2a78d6"/><text x="382" y="107" class="k">Marked deprecated (npm) or archived (PyPI)</text>
{s}<text x="40" y="{H-26}" class="s">Top 15,000 packages per registry, repository archived and not moved. 23 December 2026. Source: ScriptXeno.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-archived.html'); png = os.path.join(out, 'chart-archived@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-archived.webp'), 'WEBP', quality=90)
