# Cover for _posts/2027-01-29-mcp-server-statistics.md: a classroom reward chart where ten average MCP repos collect gold
# stars. Rows follow the measured shares: 53% have no stars, 35% have 1 to 9, 12% have 10 or more.
# Reference direction (2026-12-23): primary-school star charts with gummed foil stars; direction only, drawn for this post.
# Run from tools/covers: python cover_starchart.py, then fussybowerbird check out2/mcp-stars.html
import math
from covers import page, render

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gabarito:wght@700;900&family=Sniglet:wght@400;800&display=block">')
X0, Y0, NAME, CELL, ROW = 600, 88, 132, 48, 46
ROWS = [8, 3, 1, 2, 1, 0, 0, 0, 0, 0]


def star(cx, cy, r, rot):
    pts = ' '.join(f'{cx + (r if k % 2 == 0 else r * .45) * math.sin(math.pi * k / 5 + rot):.1f},{cy - (r if k % 2 == 0 else r * .45) * math.cos(math.pi * k / 5 + rot):.1f}' for k in range(10))
    return f'<polygon points="{pts}" fill="var(--gold)" stroke="var(--goldd)" stroke-width="2.5" stroke-linejoin="round"/>'


def cover():
    css = """
:root{--paper:oklch(74% .13 235);--card:oklch(98% .01 95);--ink:oklch(27% .09 265);--line:oklch(83% .05 235);
 --gold:oklch(84% .17 88);--goldd:oklch(66% .15 75);--red:oklch(60% .21 25);--pin:oklch(50% .19 25)}
body{background:var(--paper);color:var(--ink);font-family:"Sniglet",sans-serif}
svg.art{position:absolute;inset:0}
h1{position:absolute;left:56px;top:78px;width:500px;margin:0;font:900 92px/.95 "Gabarito";letter-spacing:-.015em;overflow-wrap:break-word;min-width:0}
.sub{position:absolute;left:58px;top:392px;width:450px;font:400 26px/1.35 "Sniglet"}
.by{position:absolute;left:58px;bottom:44px;font:400 21px "Sniglet"}
.hd{position:absolute;left:600px;top:44px;width:516px;font:800 26px "Sniglet";text-align:center}
.nm{position:absolute;left:612px;width:120px;font:400 22px/46px "Sniglet"}
"""
    w, h = NAME + CELL * 8, ROW * 10
    g = f'<rect x="{X0-26}" y="24" width="{w+52}" height="{h+96}" rx="10" fill="var(--card)"/>'
    g += ''.join(f'<circle cx="{x}" cy="42" r="9" fill="var(--pin)"/>' for x in (X0 - 6, X0 + w + 6))
    g += '<g stroke="var(--line)" stroke-width="2.5">' + ''.join(f'<path d="M{X0} {Y0+k*ROW}h{w}"/>' for k in range(11))
    g += f'<path d="M{X0} {Y0}v{h}"/>' + ''.join(f'<path d="M{X0+NAME+k*CELL} {Y0}v{h}"/>' for k in range(9)) + '</g>'
    for r, n in enumerate(ROWS):
        g += ''.join(star(X0 + NAME + CELL * (k + .5), Y0 + ROW * (r + .5), 19, ((r * 7 + k * 5) % 9 - 4) * .06) for k in range(n))
    names = ''.join(f'<div class="nm" style="top:{Y0+k*ROW}px">Server {k+1}</div>' for k in range(10))
    body = f"""<svg class="art" width="1200" height="630" viewBox="0 0 1200 630">{g}</svg>
<h1>Most MCP servers have no stars</h1>
<div class="sub">We counted all 55,437 on GitHub and 90,004 in the official registry.</div>
<div class="by">ScriptXeno, December 2026 data</div><div class="hd">GitHub star chart</div>{names}"""
    return page(FONTS, css, body)


if __name__ == '__main__':
    render('mcp-stars', cover())
