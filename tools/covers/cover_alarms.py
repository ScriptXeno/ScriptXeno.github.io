# Cover for _posts/2027-02-02-dmarc-adoption-top-1-million-domains.md: eight burglar-alarm positions on a painted brick
# wall, in the measured eighths (no usable DMARC policy 50.1%, p=none 24.6%, quarantine 12.8%, reject 12.5%).
# Reference direction (2026-12-23): British bell-box sirens on house fronts; direction only, drawn for this post.
# Run from tools/covers: python cover_alarms.py, then fussybowerbird check out2/dmarc-alarms.html
from covers import page, render

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rethink+Sans:wght@500;600;800&display=block">')
X, Y, DX, DY = 640, 76, 134, 262


def box(k, kind):
    x, y = X + (k % 4) * DX, Y + (k // 4) * DY
    shape = f'M{x} {y+18}q0-18 18-18h70q18 0 18 18v62l-24 50h-58l-24-50z'
    if kind == 'empty':
        dots = ''.join(f'<circle cx="{x+a}" cy="{y+b}" r="4.5" fill="var(--ink)"/>' for a, b in ((22, 22), (84, 22), (34, 106), (72, 106)))
        return (f'<path d="{shape}" fill="var(--ghost)"/>{dots}'
                f'<path d="M{x+53} {y+48}c0 20-14 14-12 34" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"/>')
    lamp = {'none': 'var(--off)', 'quarantine': 'var(--amber)', 'reject': 'var(--red)'}[kind]
    cable = (f'<path d="M{x+53} {y+130}v14M{x+53} {y+156}v10" stroke="var(--ink)" stroke-width="5"/>'
             if kind == 'none' else f'<path d="M{x+53} {y+130}v36" stroke="var(--ink)" stroke-width="5"/>')
    rays = '' if kind == 'none' else ''.join(
        f'<path d="M{x+a} {y+b}l{c} {d}" stroke="{lamp}" stroke-width="6" stroke-linecap="round"/>' for a, b, c, d in ((53, -14, 0, -20), (20, -10, -10, -17), (86, -10, 10, -17)))
    return (f'{cable}{rays}<path d="{shape}" fill="var(--yel)" stroke="var(--ink)" stroke-width="4"/>'
            f'<rect x="{x+23}" y="{y+16}" width="60" height="30" rx="15" fill="{lamp}" stroke="var(--ink)" stroke-width="4"/>'
            f'<path d="M{x+36} {y+66}h34M{x+36} {y+78}h34M{x+36} {y+90}h34" stroke="var(--ink)" stroke-width="4"/>')


def cover():
    css = """
:root{--paper:oklch(86% .055 165);--mortar:oklch(80% .06 165);--ghost:oklch(76% .06 165);--ink:oklch(25% .06 265);
 --yel:oklch(88% .16 95);--amber:oklch(72% .17 58);--red:oklch(58% .22 27);--off:oklch(66% .02 265)}
body{background:var(--paper);color:var(--ink);font-family:"Rethink Sans",sans-serif}
svg.art{position:absolute;inset:0}
h1{position:absolute;left:58px;top:62px;width:540px;margin:0;font:800 82px/.98 "Rethink Sans";letter-spacing:-.02em;overflow-wrap:break-word;min-width:0}
.sub{position:absolute;left:60px;top:356px;width:480px;font:500 27px/1.35 "Rethink Sans"}
.by{position:absolute;left:60px;bottom:48px;font:600 21px "Rethink Sans"}
.lb{position:absolute;text-align:center;font:600 24px/1.15 "Rethink Sans"}
"""
    bricks = ''.join(f'<path d="M0 {y}H1200" />' for y in range(35, 630, 35))
    for r in range(18):
        bricks += ''.join(f'<path d="M{x} {r*35}v35"/>' for x in range(40 if r % 2 else 0, 1200, 80))
    kinds = ['empty'] * 4 + ['none', 'none', 'quarantine', 'reject']
    art = f'<svg class="art" width="1200" height="630" viewBox="0 0 1200 630"><g stroke="var(--mortar)" stroke-width="3">{bricks}</g>{"".join(box(k, t) for k, t in enumerate(kinds))}</svg>'
    lab = lambda x, w, y, t: f'<div class="lb" style="left:{x}px;width:{w}px;top:{y}px">{t}</div>'
    body = f"""{art}<h1>Who has a DMARC policy that works?</h1>
<div class="sub">Of every eight domains in the top million, two ask for forged mail to be stopped.</div>
<div class="by">ScriptXeno, original data</div>
{lab(X, DX*3+106, Y+148, 'Half have no usable policy')}
{lab(X-10, DX+126, Y+DY+176, 'p=none: just watching')}
{lab(X+DX*2-14, 134, Y+DY+176, 'quarantine')}{lab(X+DX*3-14, 134, Y+DY+176, 'reject')}"""
    return page(FONTS, css, body)


if __name__ == '__main__':
    render('dmarc-alarms', cover())
