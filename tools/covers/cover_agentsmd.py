# Cover for 2026-12-17-agents-md-vs-claude-md: workshop-manual wiring diagram.
# Material: car repair manual colour plate (cream stock, black keyline, colour-coded looms with tracer wires).
# Bundle height is to scale: counts from the post's 963-repo table. Run from tools/covers: python cover_agentsmd.py
from covers import svg, page, render

def agentsmd():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700'
             '&family=Barlow:wght@400;500;600&display=block">')
    css = """
:root{--paper:oklch(94% .028 95);--ink:oklch(24% .02 250);--muted:oklch(44% .02 250);--block:oklch(88% .035 95);
 --red:oklch(54% .19 28);--blue:oklch(45% .12 250);--green:oklch(50% .11 155);--yellow:oklch(80% .155 88);--dead:oklch(62% .015 250);
 --display:"Barlow Condensed",sans-serif;--body:"Barlow",sans-serif}
body{color:var(--ink);font-family:var(--body)}
.frame{position:absolute;inset:22px;border:2px solid var(--ink)}
h1{position:absolute;left:56px;top:50px;font:700 94px/.9 var(--display);letter-spacing:-.015em}
h1 span{display:block;font-weight:500;font-size:54px;line-height:1.02;color:var(--red)}
.sub{position:absolute;left:58px;top:304px;width:340px;font:500 25px/1.32 var(--body)}
.key{position:absolute;left:58px;bottom:54px;width:370px;font:500 19px/1.4 var(--body);color:var(--muted)}
.dia{position:absolute;left:0;top:0}
.dia text{font-family:var(--display);fill:var(--ink)}
"""
    B = [(290, 'Import only', 'red'), (238, 'Symlink', 'blue'), (142, 'Import plus extra lines', 'green'),
         (84, 'Same text, other ways', 'yellow'), (209, 'Not connected', 'dead')]
    x0, x1, k, gap, yl = 560, 1090, .385, 29, 71
    s, y = '', yl
    for i, (n, label, c) in enumerate(B):
        h = n * k; wires = max(3, round(h / 9)); step = h / wires
        lift = (9, 9, 9, 9, 0)[i]
        for w in range(wires):
            a = y + step * (w + .5)
            col = f'var(--{c})'
            if c == 'dead':
                for d in (f'M{x0} {a} H{x0 + 78 + (w * 37) % 46}', f'M{x1} {a} H{x1 - 78 - (w * 53) % 46}'):
                    s += f'<path d="{d}" stroke="{col}" stroke-width="{step - 2.4:.1f}" fill="none"/>'
            else:
                d = f'M{x0} {a} C{x0 + 130} {a} {x0 + 110} {a + lift} {(x0 + x1) / 2} {a + lift} S{x1 - 130} {a} {x1} {a}'
                s += f'<path d="{d}" stroke="{col}" stroke-width="{step - 2.4:.1f}" fill="none"/>'
        cy = y + h / 2 + lift; size = 34 if h > 40 else 28; tw = len(label) * size * .375 + len(str(n)) * size * .5 + 42
        mx = (x0 + x1) / 2
        s += (f'<rect x="{mx - tw / 2}" y="{cy - size * .66}" width="{tw}" height="{size * 1.32}" fill="var(--paper)" stroke="var(--ink)" stroke-width="2"/>'
              f'<text x="{mx}" y="{cy + size * .34}" text-anchor="middle" font-size="{size}" font-weight="600"><tspan font-weight="700">{n}</tspan>  {label}</text>')
        y += h + gap
    bot = y - gap
    for x, name in ((x0 - 50, 'AGENTS.md'), (x1, 'CLAUDE.md')):
        s += f'<rect x="{x}" y="{yl - 14}" width="50" height="{bot - yl + 28}" fill="var(--block)" stroke="var(--ink)" stroke-width="3"/>'
        s += f'<text transform="translate({x + 35} {(yl + bot) / 2}) rotate(-90)" text-anchor="middle" font-size="34" font-weight="700">{name}</text>'
    body = f'''<div class="frame"></div>
<h1>AGENTS.md<span>vs</span>CLAUDE.md</h1>
<div class="sub">How 963 popular GitHub repos wire the two files together</div>
<div class="key">Wire count to scale. Not connected: Claude Code doesn't load AGENTS.md by default.</div>
<svg class="dia" width="1200" height="630">{s}</svg>'''
    return page(fonts, css, body)

if __name__ == '__main__':
    render('agents-md-vs-claude-md', agentsmd())
