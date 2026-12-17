# Cover and in-post diagram for _posts/2027-01-11-n8n-production-postgresql-queue-mode-backups.md:
# an injection-moulded model-kit frame (sprue). The title is moulded as letters, each container is a part.
# Reference direction (Pinterest 'model kit sprue poster graphic design', Dec 17 2026): one-colour sprue
# posters with rounded runners, gates and tab numbers. Direction only, every shape here is drawn for this post.
# PostgreSQL, Redis and Caddy marks load from Simple Icons 16.39.0 (CC0) on jsDelivr; n8n is in icons/.
# Run from tools/covers: python cover_n8nkit.py
import math
from covers import page, render, svg

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900'
         '&family=Sometype+Mono:wght@500;700&display=block">')
CDN = 'https://cdn.jsdelivr.net/npm/simple-icons@16.39.0/icons/'

TOKENS = """
:root{--paper:oklch(89% .022 235);--pl:oklch(59% .205 25);--side:oklch(43% .16 26);--lite:oklch(70% .17 27);
 --ink:oklch(24% .04 250);--cut:oklch(89% .022 235)}
"""


def mark(name, x, y, s, color='var(--cut)'):
    if name == 'n8n':
        return f'<foreignObject x="{x}" y="{y}" width="{s}" height="{s}">{svg("n8n", s, color)}</foreignObject>'
    return (f'<foreignObject x="{x}" y="{y}" width="{s}" height="{s}"><div style="width:{s}px;height:{s}px;background:{color};'
            f'-webkit-mask:url({CDN}{name}.svg) center/contain no-repeat;mask:url({CDN}{name}.svg) center/contain no-repeat"></div></foreignObject>')


def runner(x1, y1, x2, y2, w=13):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="{w}"/>'


def gate(x1, y1, x2, y2):
    return runner(x1, y1, x2, y2, 6)


def tab(x, y, n):
    return (f'<rect x="{x-15}" y="{y-13}" width="30" height="26" rx="5" fill="var(--pl)" stroke="none"/>'
            f'<text x="{x}" y="{y+6}" class="no">{n}</text>')


def cylinder(x, y, w, h):
    r = 15
    body = f'M{x} {y+r}a{w/2} {r} 0 0 1 {w} 0v{h-2*r}a{w/2} {r} 0 0 1 {-w} 0z'
    rings = ''.join(f'<path d="M{x} {yy}a{w/2} {r} 0 0 0 {w} 0" class="cut" style="stroke-linecap:butt"/>' for yy in (y+r, y+r+20))
    return f'<path d="{body}" class="part"/>{rings}'


def box(x, y, w, h, r=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="part"/>'


def extrude(inner, depth=6):
    """Moulded look: the same drawing repeated in the side colour under the face."""
    side = ''.join(f'<g class="side" transform="translate({i},{i})">{inner}</g>' for i in [k/2 for k in range(depth*2, 0, -1)])
    return side


def cover():
    css = TOKENS + """
svg.k{position:absolute;inset:0}
.fr{stroke:var(--pl);stroke-linecap:round;fill:none}
.part{fill:var(--pl);stroke:none}
.side .fr{stroke:var(--side)}.side .part{fill:var(--side)}.side .t{fill:var(--side)}
.side .cut,.side .no,.side .lb,.side foreignObject,.side .hole{display:none}
.cut{fill:none;stroke:var(--cut);stroke-width:3.5;stroke-linecap:round}
.hole{fill:var(--cut)}
.t{font:900 192px "Big Shoulders Display";fill:var(--pl)}
.t.s{font-size:150px}
.no{font:700 17px "Sometype Mono";fill:var(--cut);text-anchor:middle}
.lb{font:700 17px "Sometype Mono";fill:var(--cut);text-anchor:middle}
"""
    # frame: outer ring plus runners at y=242 and y=418
    f = '<g class="fr">'
    f += '<rect x="44" y="40" width="1106" height="546" rx="30" stroke-width="13"/>'
    f += runner(44, 236, 1150, 236) + runner(44, 404, 1150, 404)
    f += runner(392, 40, 392, 236)
    for x in (262, 478, 694, 910):
        f += runner(x, 404, x, 586)
    # gates: title letters
    for x, y in ((98, 110), (218, 70), (288, 110)):
        f += gate(x, 40, x, y)
    for x in (98, 218, 340):
        f += gate(x, 200, x, 236)
    for x in (462, 560, 1040, 1106):
        f += gate(x, 40, x, 74)
    for x in (470, 600, 1010):
        f += gate(x, 190, x, 236)
    for x in (102, 542, 784, 1022):
        f += gate(x, 236, x, 270)
    f += gate(350, 236, 350, 260)
    for x in (102, 350, 572, 784, 1094):
        f += gate(x, 366, x, 404)
    # gates: parts
    for x in (153, 370, 586, 802, 1030):
        f += gate(x, 404, x, 440) + gate(x, 556, x, 586)
    f += '</g>'

    # moulded words
    t = ('<text x="76" y="214" class="t" textLength="286" lengthAdjust="spacingAndGlyphs">n8n</text>'
         '<text x="76" y="376" class="t s" textLength="1044" lengthAdjust="spacingAndGlyphs">PRODUCTION</text>')

    p = ''
    # in the top right bay: server chassis with drive slots
    p += box(428, 74, 690, 124, 12)
    for i in range(3):
        p += f'<rect x="{452 + i*104}" y="96" width="88" height="80" rx="6" class="cut"/>'
        p += f'<path d="M{466 + i*104} 160h60" class="cut"/>'
    for i in range(4):
        p += f'<path d="M{776 + i*18} 100v72" class="cut"/>'
    p += '<circle cx="1090" cy="136" r="13" class="hole"/>'
    p += '<text x="950" y="129" class="lb" style="font-size:20px">small Linux server</text>'
    p += '<text x="950" y="158" class="lb" style="font-size:20px">Debian 13, Docker</text>'

    # row of parts
    p += cylinder(96, 436, 114, 126) + mark('postgresql', 131, 486, 44) + '<text x="153" y="550" class="lb">postgres</text>'
    p += box(312, 440, 116, 118) + mark('redis', 347, 456, 46) + '<text x="370" y="542" class="lb">redis</text>'
    # padlock body for HTTPS
    p += '<path d="M552 476v-14a34 34 0 0 1 68 0v14h-15v-14a19 19 0 0 0-38 0v14z" class="part"/>'
    p += box(528, 470, 116, 90) + mark('caddy', 565, 480, 42) + '<text x="586" y="546" class="lb">caddy</text>'
    # worker: gear
    teeth = ''
    for k in range(10):
        a = k * 36
        teeth += f'<rect x="791" y="436" width="22" height="22" rx="3" class="part" transform="rotate({a} 802 498)"/>'
    p += teeth + '<circle cx="802" cy="498" r="52" class="part"/>' + mark('n8n', 780, 466, 44) + '<text x="802" y="527" class="lb">worker</text>'
    # runner sidecar: hexagonal block with braces
    pts = ' '.join(f'{1030 + 72*math.cos(math.radians(a)):.1f},{498 + 64*math.sin(math.radians(a)):.1f}' for a in range(0, 360, 60))
    p += f'<polygon points="{pts}" class="part"/><text x="1030" y="497" class="lb" style="font-size:40px">{{ }}</text><text x="1030" y="530" class="lb">runner</text>'

    # tab numbers on the runners
    n = tab(262, 498, 'A1') + tab(478, 498, 'A2') + tab(694, 498, 'A3') + tab(910, 498, 'A4') + tab(392, 138, 'B1')
    art = f + t + p + n
    body = f'<svg class="k" width="1200" height="630" viewBox="0 0 1200 630">{extrude(art)}{art}</svg>'
    return page(FONTS, css, body)


def layout():
    css = TOKENS + """
svg.k{position:absolute;inset:0}
.w{stroke:var(--pl);stroke-width:9;fill:none;stroke-linejoin:round;stroke-linecap:round}
.b{fill:var(--pl)}.side{fill:var(--side)}
.n{font:800 34px "Big Shoulders Display";fill:var(--cut)}
.d{font:500 17px "Sometype Mono";fill:var(--cut)}
.l{font:700 17px "Sometype Mono";fill:var(--ink)}
.h{font:800 40px "Big Shoulders Display";fill:var(--ink)}
"""
    def block(x, y, w, h, icon, name, line):
        ic = mark(icon, x+20, y+22, 46)
        return (f'<rect x="{x+6}" y="{y+6}" width="{w}" height="{h}" rx="12" class="side"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" class="b"/>'
                f'{ic}<text x="{x+82}" y="{y+57}" class="n">{name}</text><text x="{x+20}" y="{y+h-20}" class="d">{line}</text>')
    s = '<text x="50" y="76" class="h">Where a webhook goes in queue mode</text>'
    s += '<defs><marker id="a" markerWidth="4" markerHeight="4" refX="1.6" refY="2" orient="auto"><path d="M0 0L3.4 2L0 4z" fill="var(--pl)"/></marker></defs>'
    w = lambda d: f'<path d="{d}" class="w" marker-end="url(#a)"/>'
    s += w('M300 200H346') + w('M660 200H836')
    s += w('M985 266V364') + w('M840 440H676')
    s += w('M505 266V364')
    s += block(50, 140, 240, 120, 'caddy', 'Caddy', 'HTTPS, ports 80, 443')
    s += block(360, 140, 290, 120, 'n8n', 'n8n main', 'editor, webhooks')
    s += block(850, 140, 290, 120, 'redis', 'Redis', 'the job queue')
    s += block(850, 380, 290, 120, 'n8n', 'n8n worker', 'runs the executions')
    s += block(360, 380, 290, 120, 'postgresql', 'PostgreSQL', 'data and binary files')
    s += '<text x="682" y="184" class="l">1. enqueue</text><text x="1004" y="322" class="l">2. take job</text>'
    s += '<text x="682" y="408" class="l">3. save result</text><text x="524" y="322" class="l">settings, executions</text>'
    s += '<path d="M985 510V540" class="w"/>'
    s += '<rect x="856" y="546" width="290" height="58" rx="12" class="side"/><rect x="850" y="540" width="290" height="58" rx="12" class="b"/><text x="870" y="576" class="d" style="font-weight:700">{ } its own task runner</text>'
    s += '<text x="50" y="576" class="l">Every n8n process shares the same database and N8N_ENCRYPTION_KEY.</text>'
    return page(FONTS, css, f'<svg class="k" width="1200" height="630" viewBox="0 0 1200 630">{s}</svg>')


if __name__ == '__main__':
    render('n8n-production-postgresql-queue-mode-backups', cover())
    render('queue-mode-layout', layout())
