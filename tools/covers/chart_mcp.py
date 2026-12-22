# Chart for _posts/2027-01-29-mcp-server-statistics.md: new MCP repos on GitHub and new names in the official registry per month.
# Same unit, one axis. December 2026 left out (snapshot 14 Dec). Figures from mcp_stats.py.
import os, subprocess
from PIL import Image
from covers import CHROME, HERE
W, H = 1200, 640
GH = [85, 129, 563, 801, 655, 758, 655, 612, 543, 602, 590, 672, 951, 1716, 3197, 2893, 3027, 3137, 3096, 3317, 4814, 8217, 9152]
RG = [None] * 8 + [436, 277, 163, 257, 362, 1015, 1837, 2455, 2814, 3683, 4904, 6358, 11636, 15916, 25089]
X0, X1, Y0, Y1, TOP = 110, 1050, 110, 540, 26000
X = lambda i: X0 + i * (X1 - X0) / 22; Y = lambda v: Y1 - v / TOP * (Y1 - Y0)
M = ['Jan 2025', 'Jul 2025', 'Jan 2026', 'Jul 2026', 'Nov 2026']; MI = [0, 6, 12, 18, 22]
s = ''.join(f'<line x1="{X0}" x2="{X1}" y1="{Y(t):.0f}" y2="{Y(t):.0f}" stroke="#e6e3da" stroke-width="2"/><text x="{X0-12}" y="{Y(t)+8:.0f}" text-anchor="end" class="a">{f"{t:,}"}</text>' for t in (0, 5000, 10000, 15000, 20000, 25000))
s += ''.join(f'<text x="{X(i):.0f}" y="{Y1+36}" text-anchor="middle" class="a">{m}</text>' for i, m in zip(MI, M))
for d, c, l in ((RG, '#eb6834', 'Registry'), (GH, '#2a78d6', 'GitHub')):
    p = [(X(i), Y(v)) for i, v in enumerate(d) if v is not None]
    s += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><circle cx="{p[-1][0]:.1f}" cy="{p[-1][1]:.1f}" r="7" fill="{c}" stroke="#fbfaf6" stroke-width="2"/>'
    s += f'<text x="{p[-1][0]+16:.0f}" y="{p[-1][1]+2:.0f}" class="b">{l}</text><text x="{p[-1][0]+16:.0f}" y="{p[-1][1]+28:.0f}" class="a">{d[-1]:,}</text>'
html = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700&display=block">
<style>*{{margin:0}}html,body{{width:{W}px;height:{H}px;overflow:clip;background:#fbfaf6}}text{{font-family:Archivo;fill:#1d1d1f}}.t{{font-size:30px;font-weight:700}}.a{{font-size:21px;font-weight:500;fill:#4a4842}}.b{{font-size:22px;font-weight:700}}.s{{font-size:19px;font-weight:500;fill:#5b5950}}</style>
<svg width="{W}" height="{H}"><text x="40" y="58" class="t">New MCP servers per month</text>{s}<text x="40" y="616" class="s">GitHub: repositories with the topic mcp-server, by creation month. Registry: active names, by first publication. Source: ScriptXeno.</text></svg>'''
out = os.path.join(HERE, 'out2'); hp = os.path.join(out, 'chart-mcp.html'); png = os.path.join(out, 'chart-mcp@2x.png')
open(hp, 'w', encoding='utf-8').write(html)
subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={W},{H}', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')], capture_output=True, timeout=120)
Image.open(png).convert('RGB').resize((W, H), Image.LANCZOS).save(os.path.join(out, 'chart-mcp.webp'), 'WEBP', quality=90)
