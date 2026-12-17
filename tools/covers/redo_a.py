# Replacement covers for old posts, set A. One post, one print object; see THEMES.md for the reference directions.
# Run from tools/covers: python redo_a.py [name ...]
import math, random, sys
from covers import page, render, svg

CDN = 'https://cdn.jsdelivr.net/npm/simple-icons@16.39.0/icons/'


def fonts(q):
    return f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{q}&display=block">'


def canvas(inner, defs=''):
    return f'<svg width="1200" height="630" viewBox="0 0 1200 630" style="position:absolute;inset:0"><defs>{defs}</defs>{inner}</svg>'


def icon(name, x, y, s, color, rot=0):
    """A local mark placed inside an SVG canvas."""
    return (f'<foreignObject x="{x}" y="{y}" width="{s}" height="{s}" transform="rotate({rot} {x+s/2} {y+s/2})">'
            f'{svg(name, s, color)}</foreignObject>')


def blob(cx, cy, rx, ry, seed, n=9, j=.12):
    """Closed smooth stone outline."""
    r = random.Random(seed)
    p = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + r.uniform(-j, j)
        p.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    d = ''
    for i in range(n):
        p0, p1, p2, p3 = p[i-1], p[i], p[(i+1) % n], p[(i+2) % n]
        c1 = (p1[0] + (p2[0]-p0[0])/6, p1[1] + (p2[1]-p0[1])/6)
        c2 = (p2[0] - (p3[0]-p1[0])/6, p2[1] - (p3[1]-p1[1])/6)
        if i == 0:
            d = f'M{p1[0]:.1f} {p1[1]:.1f}'
        d += f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d + 'z'


# ---------------------------------------------------------------- 38 raked sand garden, seen from above
def zen():
    css = """
:root{--paper:#d8ccb4;--rake:#b9ab8e;--lite:#ebe2cf;--ink:#26241f;--moss:#6d7a3c;--moss2:#56622d;--clay:#c9673f;--stone:#4b4a47;--stone2:#35342f}
text{font-family:"Zen Antique";fill:var(--ink)}
"""
    stones = [(842, 250, 118, 92, 3, 'clay'), (1040, 452, 78, 62, 11, 'stone'), (676, 486, 46, 37, 5, 'stone')]
    R = [235, 150, 88]
    lines = ''
    for y in range(-4, 640, 13):
        lines += f'<path d="M0 {y}H1200" stroke="var(--rake)" stroke-width="4.6"/><path d="M0 {y+4}H1200" stroke="var(--lite)" stroke-width="2.6"/>'
    mask = '<mask id="m"><rect width="1200" height="630" fill="#fff"/>' + ''.join(
        f'<circle cx="{s[0]}" cy="{s[1]}" r="{r}" fill="#000"/>' for s, r in zip(stones, R)) + '</mask>'
    g = f'<rect width="1200" height="630" fill="var(--paper)"/><g mask="url(#m)">{lines}</g>'
    for (cx, cy, rx, ry, sd, c), r in reversed(list(zip(stones, R))):
        g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="var(--paper)"/>'
        q = r
        while q > min(rx, ry) * .8:
            g += f'<circle cx="{cx}" cy="{cy}" r="{q}" fill="none" stroke="var(--rake)" stroke-width="4.6"/><circle cx="{cx}" cy="{cy}" r="{q-4}" fill="none" stroke="var(--lite)" stroke-width="2.6"/>'
            q -= 13
    for cx, cy, rx, ry, sd, c in stones:
        g += f'<path d="{blob(cx, cy, rx*1.2, ry*1.2, sd+40, 13, .07)}" fill="var(--moss2)"/><path d="{blob(cx-3, cy-4, rx*1.15, ry*1.14, sd+41, 13, .07)}" fill="var(--moss)"/>'
        g += f'<path d="{blob(cx+7, cy+9, rx*.94, ry*.94, sd)}" fill="var(--stone2)"/>'
        g += f'<path d="{blob(cx, cy, rx*.94, ry*.94, sd)}" fill="{"var(--clay)" if c=="clay" else "var(--stone)"}"/>'
    g += icon('claude', 787, 193, 110, '#f6ead9') + icon('opencode', 1009, 421, 62, '#ebe2cf')
    # smoothed patch for the title
    g += '<rect x="0" y="66" width="560" height="372" fill="var(--paper)"/>'
    g += '<path d="M560 66V438" stroke="var(--rake)" stroke-width="4.6"/><path d="M564 66V438" stroke="var(--lite)" stroke-width="2.6"/>'
    g += ('<text x="64" y="160" font-size="76">Claude Code</text><text x="64" y="256" font-size="76">+ OpenCode</text>'
          '<text x="64" y="352" font-size="76">Zen</text>'
          '<text x="216" y="318" font-size="32">Cheaper than Max.</text><text x="216" y="358" font-size="32">Not unlimited.</text>')
    return page(fonts('family=Zen+Antique'), css, canvas(g, mask))


# ---------------------------------------------------------------- 39 till receipt that never stops
def receipt():
    css = """
:root{--paper:#e4432b;--slip:#fbfaf5;--slip2:#e9e6dc;--ink:#1c1b22;--fade:#5d5b66;--deep:#b62f1b}
.r{position:absolute;background:var(--slip);color:var(--ink);font:400 33px/1.2 "VT323"}
.a{left:86px;top:-30px;width:590px;height:720px;transform:rotate(-3deg);padding:62px 40px 0}
.b{left:726px;top:-60px;width:300px;height:760px;transform:rotate(7deg);background:var(--slip2);color:var(--fade);padding:20px 22px;font-size:25px;line-height:1.16}
.c{left:960px;top:-60px;width:300px;height:760px;transform:rotate(-9deg);background:var(--slip);color:var(--ink);padding:20px 22px;font-size:25px;line-height:1.16}
.sh{position:absolute;background:var(--deep)}
h1{font:400 94px/.84 "VT323";text-align:center;margin-bottom:14px}
.l{display:flex;justify-content:space-between;gap:16px}.l b{font-weight:400;white-space:nowrap}
hr{border:0;border-top:3px dashed var(--ink);margin:12px 0}
.t{font-size:58px;line-height:1}
.ce{text-align:center}
"""
    def calls(a, n):
        return ''.join(f'<div class="l"><span>tool call</span><b>{i:,}</b></div>' for i in range(a, a+n))
    b = ('<div class="sh" style="left:738px;top:-50px;width:300px;height:760px;transform:rotate(7deg)"></div>'
         f'<div class="r b">{calls(13966, 26)}</div>'
         '<div class="sh" style="left:972px;top:-50px;width:300px;height:760px;transform:rotate(-9deg)"></div>'
         f'<div class="r c">{calls(13941, 26)}</div>'
         '<div class="sh" style="left:100px;top:-18px;width:590px;height:720px;transform:rotate(-3deg)"></div>'
         '<div class="r a"><h1>THE RUNAWAY<br>AGENT BILL</h1><hr>'
         '<div class="l"><span>Loop, 14,000 tool calls</span><b>$437</b></div>'
         '<div class="l"><span>Update checker, one night</span><b>~$6,000</b></div>'
         '<div class="l"><span>Uber, 2026 AI coding budget</span><b>4 months</b></div><hr>'
         '<div class="l t"><span>LIMIT SET</span><b>NONE</b></div><hr>'
         '<div class="ce" style="font-size:34px">Set a hard spend limit before<br>you turn on agent mode</div></div>')
    return page(fonts('family=VT323'), css, b)


# ---------------------------------------------------------------- 56 fight poster, two claws
def claw(flip=False):
    """Crab claw in a 400x300 box, pointing right."""
    d = ('<path class="c" d="M-140 226C-40 178 62 160 112 168C112 110 160 44 244 26C306 14 356 40 384 88C340 84 306 100 290 128'
         'C322 132 360 146 388 178C362 236 300 268 232 262C180 258 138 238 118 212C70 226 -20 250 -140 300z"/>'
         '<path class="k" d="M290 128C270 138 262 152 262 166M300 108l14 -16M326 96l10 -18M316 140l6 18M344 150l0 20" />'
         '<path class="k" d="M112 168C108 184 110 198 118 212M60 168c-6 20 -4 44 6 62"/>')
    return d


def boxing():
    css = """
:root{--paper:#f3c62f;--red:#d4281c;--blue:#1d3f8f;--ink:#191512;--cream:#fbf1d4}
text{font-family:"Anton";fill:var(--ink)}
.c{stroke:var(--ink);stroke-width:7;stroke-linejoin:round}.k{fill:none;stroke:var(--ink);stroke-width:6;stroke-linecap:round}
.w{font-family:"Alfa Slab One"}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<path d="M0 0H1200V112H0z" fill="var(--ink)"/>'
    g += '<text x="600" y="86" font-size="76" text-anchor="middle" textLength="1080" lengthAdjust="spacingAndGlyphs" style="fill:var(--paper)">SELF-HOSTED AGENT ON A TINY BOARD</text>'
    # centre burst
    pts = []
    for i in range(36):
        a = math.pi * 2 * i / 36; r = 205 if i % 2 == 0 else 142
        pts.append(f'{600 + r*1.15*math.cos(a):.0f},{290 + r*.86*math.sin(a):.0f}')
    g += f'<polygon points="{" ".join(pts)}" fill="var(--cream)" stroke="var(--ink)" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<g transform="translate(60,196) scale(.84)" style="fill:var(--red)">{claw()}</g>'
    g += f'<g transform="translate(1190,140) scale(-1.18,1.18)" style="fill:var(--blue)">{claw()}</g>'
    g += '<circle cx="572" cy="290" r="54" fill="var(--ink)"/><text x="572" y="312" font-size="60" text-anchor="middle" style="fill:var(--paper)">VS</text>'
    # corners
    g += '<rect x="0" y="446" width="1200" height="184" fill="var(--cream)"/><path d="M0 446H1200" stroke="var(--ink)" stroke-width="7"/><path d="M600 446V630" stroke="var(--ink)" stroke-width="7"/>'
    g += '<text x="40" y="546" class="w" font-size="84" textLength="520" lengthAdjust="spacingAndGlyphs" style="fill:var(--red)">PicoClaw</text>'
    g += '<text x="640" y="546" class="w" font-size="84" textLength="520" lengthAdjust="spacingAndGlyphs" style="fill:var(--blue)">OpenClaw</text>'
    g += '<text x="42" y="604" font-size="40">$10 board, under 10MB RAM</text>'
    g += '<text x="642" y="604" font-size="40">Raspberry Pi, at least 4GB RAM</text>'
    return page(fonts('family=Anton&family=Alfa+Slab+One'), css, canvas(g))


# ---------------------------------------------------------------- 26 space-age travel poster, the apple falls up
def antigravity():
    css = """
:root{--paper:#12343b;--sky2:#1c4a50;--sun:#f2a33a;--coral:#e8603c;--cream:#f7ead0;--teal:#58a39a;--ink:#0c2226}
text{font-family:"Jost";fill:var(--cream);font-weight:800}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<circle cx="930" cy="640" r="520" fill="var(--sky2)"/><circle cx="930" cy="640" r="384" fill="var(--teal)"/><circle cx="930" cy="640" r="264" fill="var(--sun)"/>'
    # starbursts
    def star(x, y, r, c):
        s = ''
        for i in range(8):
            a = math.pi * i / 8; k = r if i % 2 == 0 else r*.55
            s += f'<path d="M{x-k*math.cos(a):.1f} {y-k*math.sin(a):.1f}L{x+k*math.cos(a):.1f} {y+k*math.sin(a):.1f}" stroke="{c}" stroke-width="3.5"/>'
        return s + f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>'
    g += star(512, 92, 40, 'var(--sun)') + star(1158, 60, 28, 'var(--cream)') + star(640, 214, 18, 'var(--cream)') + star(1150, 330, 22, 'var(--sun)')
    # fan of rising lines under the apple
    for i in range(-4, 5):
        g += f'<path d="M{930+i*62} 630L{930+i*20} 352" stroke="var(--cream)" stroke-width="{7-abs(i)*.9}"/>'
    # orbit ring back half, apple, front half
    g += '<g transform="rotate(-18 930 210)"><path d="M720 210a210 62 0 0 1 420 0" fill="none" stroke="var(--cream)" stroke-width="9"/></g>'
    ap = ('M870 118C838 92 776 98 762 160C750 216 786 296 832 312C848 317 858 306 870 306C882 306 892 317 908 312C954 296 990 216 978 160C964 98 902 92 870 118z')
    g += '<g transform="translate(60,0)">'
    g += f'<path d="{ap}" fill="var(--coral)"/><path d="M870 118C902 92 964 98 978 160C990 216 954 296 908 312C892 317 882 306 870 306z" fill="#c94a2b"/>'
    g += '<path d="M868 122C866 96 872 70 888 52" stroke="var(--ink)" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M880 84C902 50 944 44 972 56C952 88 914 100 880 84z" fill="var(--teal)"/>'
    g += '</g><g transform="rotate(-18 930 210)"><path d="M720 210a210 62 0 0 0 420 0" fill="none" stroke="var(--cream)" stroke-width="9"/><circle cx="754" cy="244" r="17" fill="var(--sun)"/></g>'
    g += ('<text x="56" y="330" font-size="50" style="font-weight:500">Google</text>'
          '<text x="52" y="440" font-size="124" style="letter-spacing:-5px">Antigravity</text>'
          '<text x="56" y="520" font-size="44" style="font-weight:600;fill:var(--sun)">Yes, it\'s a VS Code fork.</text>'
          '<text x="56" y="572" font-size="44" style="font-weight:600">Extension, models, free tier.</text>')
    return page(fonts('family=Jost:wght@500;600;800'), css, canvas(g))


# ---------------------------------------------------------------- 41 fruit stickers
def fruit():
    css = """
:root{--paper:#f6a21b;--skin:#ee8d0d;--green:#12653a;--red:#cf2430;--cream:#fff6df;--blue:#1b4b9c;--ink:#1f1a14;--yellow:#ffd83a}
text{text-anchor:middle}
.d{font-family:"Chango"}.s{font-family:"Lilita One"}.p{font-family:"Pacifico"}.o{font-family:"Oswald";font-weight:700}
"""
    r = random.Random(4)
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for _ in range(520):
        x, y = r.uniform(0, 1200), r.uniform(0, 630)
        g += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(2,5):.1f}" ry="{r.uniform(2,4):.1f}" fill="var(--skin)"/>'
    defs = ''
    n = [0]

    def oval(cx, cy, rx, ry, rot, bg, rim, inner):
        return (f'<g transform="translate({cx},{cy}) rotate({rot})"><ellipse cx="5" cy="7" rx="{rx}" ry="{ry}" fill="#c96f05"/>'
                f'<ellipse rx="{rx}" ry="{ry}" fill="{rim}"/><ellipse rx="{rx-9}" ry="{ry-9}" fill="{bg}"/>{inner}</g>')

    def arc(txt, rr, size, fill, bottom=False, cls='o'):
        nonlocal defs
        n[0] += 1
        d = f'M{-rr} 0a{rr} {rr} 0 0 0 {2*rr} 0' if bottom else f'M{-rr} 0a{rr} {rr} 0 0 1 {2*rr} 0'
        defs += f'<path id="a{n[0]}" d="{d}"/>'
        return f'<text class="{cls}" font-size="{size}" fill="{fill}"><textPath href="#a{n[0]}" startOffset="50%">{txt}</textPath></text>'

    # hero sticker
    g += oval(420, 316, 346, 250, -6, 'var(--green)', 'var(--cream)',
              '<ellipse rx="318" ry="222" fill="none" stroke="var(--yellow)" stroke-width="5"/>'
              '<text class="d" y="-82" font-size="66" fill="var(--yellow)">FREE AI</text>'
              '<text class="d" y="4" font-size="92" fill="var(--cream)">CODING</text>'
              '<text class="d" y="88" font-size="92" fill="var(--cream)">TOOLS</text>'
              '<text class="o" y="150" font-size="38" fill="var(--yellow)">No credit card needed</text>')
    # $0 sticker
    g += (f'<g transform="translate(776,130) rotate(10)"><circle cx="5" cy="7" r="112" fill="#c96f05"/><circle r="112" fill="var(--cream)"/><circle r="102" fill="var(--red)"/>'
          f'<text class="d" y="36" font-size="96" fill="var(--cream)">$0</text></g>')
    g += oval(1036, 128, 138, 84, 8, 'var(--cream)', 'var(--green)', '<text class="s" y="17" font-size="50" fill="var(--green)">OpenCode</text>')
    g += oval(1062, 318, 120, 92, -10, 'var(--blue)', 'var(--cream)', '<text class="p" y="20" font-size="64" fill="var(--cream)">Cline</text>')
    g += oval(856, 324, 92, 92, 6, 'var(--yellow)', 'var(--ink)', '<text class="d" y="12" font-size="38" fill="var(--ink)">Aider</text>')
    g += oval(828, 514, 112, 78, -12, 'var(--red)', 'var(--cream)', '<text class="s" y="20" font-size="58" fill="var(--cream)">Goose</text>')
    g += oval(1056, 510, 126, 84, 7, 'var(--yellow)', 'var(--red)', '<text class="o" y="-2" font-size="46" fill="var(--red)">KILO</text><text class="o" y="42" font-size="46" fill="var(--red)">CODE</text>')
    return page(fonts('family=Chango&family=Lilita+One&family=Pacifico&family=Oswald:wght@700'), css, canvas(g, defs))


# ---------------------------------------------------------------- 60 security envelope linings
def envelope():
    css = """
:root{--paper:#f4f1ea;--b1:#2b4fa3;--b2:#1f3a6e;--b3:#5f86c9;--k:#3c4148;--g:#3f7d6b;--win:#fffdf6;--ink:#16202e;--red:#c8372d}
text{font-family:"Libre Franklin";fill:var(--ink)}
"""
    P = {
        'p1': (26, 26, '<rect width="26" height="26" fill="#eef1f7"/><path d="M0 13a13 13 0 0 1 26 0M0 26a13 13 0 0 1 26 0M-13 13a13 13 0 0 0 26 0M13 13a13 13 0 0 0 26 0" fill="none" stroke="var(--b1)" stroke-width="3.4"/>'),
        'p2': (18, 18, '<rect width="18" height="18" fill="var(--b2)"/><path d="M9 2.5v13M2.5 9h13" stroke="#e9eef7" stroke-width="3.2"/>'),
        'p3': (34, 20, '<rect width="34" height="20" fill="#e6ecf6"/><path d="M0 10q8.5 -12 17 0t17 0M0 20q8.5 -12 17 0t17 0M0 0q8.5 -12 17 0t17 0" fill="none" stroke="var(--b3)" stroke-width="4"/>'),
        'p4': (22, 22, '<rect width="22" height="22" fill="#eceae4"/><path d="M0 0L22 22M22 0L0 22" stroke="var(--k)" stroke-width="3.6"/><circle cx="11" cy="0" r="3" fill="var(--k)"/><circle cx="11" cy="22" r="3" fill="var(--k)"/>'),
        'p5': (30, 30, '<rect width="30" height="30" fill="#e5efeb"/><circle cx="15" cy="15" r="11" fill="none" stroke="var(--g)" stroke-width="3.4"/><circle cx="15" cy="15" r="4.5" fill="var(--g)"/><circle cx="0" cy="0" r="4.5" fill="var(--g)"/><circle cx="30" cy="0" r="4.5" fill="var(--g)"/><circle cx="0" cy="30" r="4.5" fill="var(--g)"/><circle cx="30" cy="30" r="4.5" fill="var(--g)"/>'),
        'p6': (14, 14, '<rect width="14" height="14" fill="#dfe6f3"/><path d="M0 14L14 0M-3 3L3 -3M11 17L17 11" stroke="var(--b1)" stroke-width="4.4"/>'),
        'p7': (40, 24, '<rect width="40" height="24" fill="var(--k)"/><path d="M0 12h12l8 -9l8 9h12M12 12l8 9l8 -9" fill="none" stroke="#eceae4" stroke-width="3"/>'),
    }
    defs = ''.join(f'<pattern id="{k}" width="{w}" height="{h}" patternUnits="userSpaceOnUse">{b}</pattern>' for k, (w, h, b) in P.items())
    r = random.Random(8)

    def torn(x0, x1, pid, rot):
        """vertical strip with a torn white edge"""
        def edge(x):
            return [(x + r.uniform(-7, 7), y) for y in range(-60, 700, 14)]
        a, b = edge(x0), edge(x1)
        wb = [(x + r.uniform(7, 15), y) for x, y in b]
        poly = lambda p: ' '.join(f'{x:.1f},{y}' for x, y in p)
        return (f'<g transform="rotate({rot} {(x0+x1)/2} 315)"><polygon points="{poly(a + wb[::-1])}" fill="var(--win)"/>'
                f'<polygon points="{poly(a + b[::-1])}" fill="url(#{pid})"/></g>')
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for x0, x1, pid, rot in reversed([(-60, 170, 'p1', 2), (150, 330, 'p4', -3), (310, 520, 'p5', 3), (500, 690, 'p2', -2), (670, 860, 'p3', 3), (840, 1030, 'p7', -3), (1010, 1290, 'p6', 2)]):
        g += torn(x0, x1, pid, rot)
    # address window
    g += '<rect x="150" y="128" width="900" height="374" rx="40" fill="var(--win)" stroke="var(--ink)" stroke-width="5"/>'
    g += ('<text x="206" y="212" font-size="38" font-weight="500">How to self-host</text>'
          '<text x="200" y="336" font-size="138" font-weight="900" style="letter-spacing:-6px">BillionMail</text>'
          '<text x="206" y="402" font-size="38" font-weight="500">Bulk email from your own server</text>'
          '<text x="206" y="450" font-size="38" font-weight="500">Postfix, Dovecot, rspamd, Roundcube</text>')
    return page(fonts('family=Libre+Franklin:wght@500;900'), css, canvas(g, defs))


JOBS = {'zen': zen, 'receipt': receipt, 'boxing': boxing, 'antigravity': antigravity, 'fruit': fruit, 'envelope': envelope}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
