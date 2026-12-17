# Replacement covers for old posts, set G. Same rules as redo_a.py.
import math, random, sys
from covers import page, render, svg
from redo_a import fonts, canvas, icon, blob


# ---------------------------------------------------------------- 58 a hole cut through six sheets
def diecut():
    css = """
:root{--paper:#f4f0e8;--s1:#f4f0e8;--s2:#ffb3c7;--s3:#ff5d8f;--s4:#c22a7a;--s5:#6f1d73;--s6:#1d0f33;--ink:#1d0f33}
text{font-family:"Familjen Grotesk";font-weight:700;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--s1)"/>'

    def ragged(cx, cy, rx, ry, seed):
        r = random.Random(seed); p = []
        for i in range(34):
            a = 2*math.pi*i/34; k = 1 + r.uniform(-.1, .1)
            p.append(f'{cx+rx*k*math.cos(a):.0f} {cy+ry*k*math.sin(a):.0f}')
        return 'M' + 'L'.join(p) + 'z'
    cx, cy = 862, 318
    for i, (c, sh) in enumerate((('s2', '#d9cfc2'), ('s3', '#d98ba1'), ('s4', '#cf3f70'), ('s5', '#931c5c'), ('s6', '#4d1250'))):
        rx, ry = 316 - i*50, 286 - i*45
        d = ragged(cx + i*7, cy + i*5, rx, ry, 40 + i)
        g += f'<path d="{d}" fill="{sh}"/><path d="{d}" fill="var(--{c})" transform="translate(9,13)" clip-path="url(#k{i})"/>'
    defs = ''.join(f'<clipPath id="k{i}"><path transform="translate(-9,-13)" d="{ragged(cx + i*7, cy + i*5, 316 - i*50, 286 - i*45, 40 + i)}"/></clipPath>' for i in range(5))
    g += icon('cursor', cx - 22, cy - 34, 104, '#ffd9e3', -8)
    g += '<text x="54" y="150" font-size="72" style="letter-spacing:-3px">SpaceX owns</text><text x="54" y="228" font-size="72" style="letter-spacing:-3px">Cursor. Is the</text><text x="54" y="306" font-size="72" style="letter-spacing:-3px">hole patched?</text>'
    g += '<text x="56" y="486" font-size="38">$60 billion deal.</text><text x="56" y="536" font-size="38">No public advisory as of</text><text x="56" y="586" font-size="38">December 2026.</text>'
    return page(fonts('family=Familjen+Grotesk:wght@700'), css, canvas(g, defs))


# ---------------------------------------------------------------- 59 op-art bulge, one live cell
def opart():
    css = """
:root{--paper:#fff;--k:#0b0b0b;--r:#ff2e1f}
text{font-family:"Unbounded";font-weight:800;fill:#fff}
"""
    cx, cy, R = 800, 300, 330

    def f(x, y):
        dx, dy = x - cx, y - cy; d = math.hypot(dx, dy)
        if d >= R or d == 0: return x, y
        k = math.sin(d/R*math.pi/2)  # push outwards: big cells in the middle
        q = (d/R)**1.9*R/d if False else (1 - math.cos(d/R*math.pi/2))**.55*R/d * .0 + (d/R)**.0
        n = R*(math.asin(min(1, d/R))/(math.pi/2))
        n = R*math.sin(d/R*math.pi/2)
        return cx + dx*n/d, cy + dy*n/d
    s = 42
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for i in range(-1, 30):
        for j in range(-1, 17):
            if (i + j) % 2: continue
            x, y = i*s - 20, j*s - 36
            P = []
            for (ax, ay), (bx, by) in (((x, y), (x+s, y)), ((x+s, y), (x+s, y+s)), ((x+s, y+s), (x, y+s)), ((x, y+s), (x, y))):
                for t in range(5):
                    P.append(f(ax + (bx-ax)*t/5, ay + (by-ay)*t/5))
            g += f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in P)}" fill="var(--k)"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="92" fill="var(--r)"/><text x="{cx-2}" y="{cy+42}" font-size="128" text-anchor="middle">@</text>'
    g += '<rect x="0" y="408" width="692" height="222" fill="var(--k)"/>'
    g += '<text x="48" y="500" font-size="66" style="letter-spacing:-3px">MailGrab v2</text>' + icon('mailgrab', 572, 434, 88, '#000') + '<text x="50" y="556" font-size="30" style="font-weight:500">Concurrent crawler with an</text><text x="50" y="598" font-size="30" style="font-weight:500">MCP server for AI agents</text>'
    return page(fonts('family=Unbounded:wght@500;800'), css, canvas(g))


# ---------------------------------------------------------------- 61 county-fair rosettes on gingham
def rosettes():
    css = """
:root{--paper:#fbf7ee;--gi:#bfe0c8;--blue:#1d4fa3;--blue2:#163c7d;--red:#c92a2a;--red2:#9a1c1c;--yel:#efb21c;--yel2:#c08a0c;--cream:#fffaf0;--ink:#20242c}
text{font-family:"Chonburi";fill:var(--ink)}
.b{font-family:"Cabin";font-weight:700}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for x in range(0, 1200, 60):
        g += f'<rect x="{x}" width="30" height="630" fill="var(--gi)" opacity=".6"/>'
    for y in range(0, 630, 60):
        g += f'<rect y="{y}" width="1200" height="30" fill="var(--gi)" opacity=".6"/>'
    g += '<rect y="30" width="1200" height="120" fill="var(--cream)"/><path d="M0 30H1200M0 150H1200" stroke="var(--ink)" stroke-width="5"/><text x="600" y="112" font-size="66" text-anchor="middle">Best AI coding assistants, 2026</text>'

    def ros(cx, cy, c, R, big, small, mk, name):
        s = f'<path d="M{cx-58} {cy+60}L{cx-96} {cy+236}L{cx-58} {cy+212}L{cx-26} {cy+240}L{cx-6} {cy+70}z" fill="var(--{c}2)"/><path d="M{cx+58} {cy+60}L{cx+96} {cy+236}L{cx+58} {cy+212}L{cx+26} {cy+240}L{cx+6} {cy+70}z" fill="var(--{c}2)"/>'
        n = 28
        for i in range(n):
            a, m, b = (2*math.pi*(i+k)/n for k in (0, .5, 1))
            s += f'<path d="M{cx} {cy}L{cx+R*math.cos(a):.1f} {cy+R*math.sin(a):.1f}L{cx+(R+9)*math.cos(m):.1f} {cy+(R+9)*math.sin(m):.1f}z" fill="var(--{c})"/><path d="M{cx} {cy}L{cx+(R+9)*math.cos(m):.1f} {cy+(R+9)*math.sin(m):.1f}L{cx+R*math.cos(b):.1f} {cy+R*math.sin(b):.1f}z" fill="var(--{c}2)"/>'
        s += f'<circle cx="{cx}" cy="{cy}" r="{R*.7:.0f}" fill="var(--cream)" stroke="var(--yel)" stroke-width="6"/>'
        s += icon(mk, cx-26, cy-R*.58, 52, f'var(--{c}2)')
        s += f'<text x="{cx}" y="{cy+34}" font-size="{R*.42:.0f}" text-anchor="middle">{big}</text><text class="b" x="{cx}" y="{cy+66}" font-size="27" text-anchor="middle">{small}</text>'
        s += f'<rect x="{cx-134}" y="572" width="268" height="46" fill="var(--ink)"/><text class="b" x="{cx}" y="605" font-size="32" text-anchor="middle" style="fill:var(--cream)">{name}</text>'
        return s
    g += ros(230, 346, 'red', 138, '$19', 'a team seat', 'githubcopilot', 'GitHub Copilot')
    g += ros(970, 346, 'yel', 138, '$8', 'solo, Plus', 'cursor', 'Cursor')
    g += ros(600, 346, 'blue', 164, '46%', 'most loved', 'claude', 'Claude Code')
    return page(fonts('family=Chonburi&family=Cabin:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 62 comic panel
def comic():
    css = """
:root{--paper:#ffe11a;--m:#ff2f92;--c:#17b5e8;--k:#101010;--w:#fff}
text{font-family:"Bangers";fill:var(--k)}
.o{stroke:var(--k);stroke-width:8;stroke-linejoin:round;stroke-linecap:round}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for j, y in enumerate(range(0, 640, 20)):  # halftone fading to the right
        for x in range(0, 620, 20):
            r = 10.5*(1 - x/620)
            if r > 1: g += f'<circle cx="{x + (10 if j%2 else 0)}" cy="{y}" r="{r:.1f}" fill="var(--m)"/>'
    # burst
    r0 = random.Random(6); pts = []
    for i in range(40):
        a = 2*math.pi*i/40; k = (1.0 if i % 2 == 0 else .72)*r0.uniform(.93, 1.07)
        pts.append((790 + 400*k*math.cos(a), 290 + 280*k*math.sin(a)))
    P = lambda ox, oy: ' '.join(f'{x+ox:.0f},{y+oy:.0f}' for x, y in pts)
    g += f'<polygon points="{P(14, 18)}" fill="var(--k)"/><polygon points="{P(0, 0)}" fill="var(--w)" class="o"/>'
    g += '<g transform="rotate(-7 790 300)"><text x="806" y="376" font-size="236" text-anchor="middle" style="fill:var(--k)">/brag!</text><text x="792" y="362" font-size="236" text-anchor="middle" style="fill:var(--m);stroke:var(--k);stroke-width:7;paint-order:stroke">/brag!</text></g>'
    # megaphone
    g += '<g transform="translate(236,356) rotate(-16)"><path class="o" d="M-128 -44L96 -146V146L-128 44z" fill="var(--c)"/><path class="o" d="M96 -160h34V160H96z" fill="var(--w)"/><rect class="o" x="-178" y="-54" width="54" height="108" rx="14" fill="var(--k)"/><path class="o" d="M-96 52L-66 168H-8L-34 80z" fill="var(--w)"/>'
    g += '<g fill="#0c6f93">' + ''.join(f'<circle cx="{-40+i*24+(12 if j%2 else 0)}" cy="{30+j*22}" r="{4+i*.7:.1f}"/>' for j in range(3) for i in range(5) if 30+j*22 < 44+ (i*24+90)*.45) + '</g></g>'
    g += '<rect x="36" y="536" width="1128" height="70" fill="var(--w)" class="o"/><text x="600" y="588" font-size="48" text-anchor="middle" style="letter-spacing:1px">The Claude Code skill that makes your launch video</text>'
    return page(fonts('family=Bangers'), css, canvas(g))


# ---------------------------------------------------------------- 63 tennis court from above
def tennis():
    css = """
:root{--paper:#3f8f5f;--ct:#2a5fae;--w:#fff;--ball:#dcf03a;--sh:#1f4b8c;--ink:#0d2340}
text{font-family:"Sora";font-weight:800;fill:var(--w)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/><rect x="70" y="112" width="1060" height="460" fill="var(--ct)"/>'
    L = 'fill="none" stroke="var(--w)" stroke-width="7"'
    g += f'<rect x="70" y="112" width="1060" height="460" {L}/><path d="M70 168H1130M70 516H1130M324 168V516M876 168V516M324 342H876M70 342h18M1112 342h18" {L}/>'
    g += '<rect x="606" y="88" width="14" height="512" fill="var(--sh)"/>'
    g += '<path d="M600 84V600" stroke="var(--ink)" stroke-width="12"/><path d="M600 84V600" stroke="#fff" stroke-width="4" stroke-dasharray="4 8"/><circle cx="600" cy="84" r="11" fill="var(--ink)"/><circle cx="600" cy="600" r="11" fill="var(--ink)"/>'
    g += '<text x="300" y="72" font-size="56" text-anchor="middle">Cursor</text><text x="900" y="72" font-size="56" text-anchor="middle">Claude Code</text>'
    g += icon('cursor', 144, 276, 130, '#fff') + icon('claude', 924, 276, 134, '#fff')
    g += '<text x="462" y="300" font-size="104" text-anchor="middle" style="letter-spacing:-5px">19%</text><text x="738" y="300" font-size="104" text-anchor="middle" style="letter-spacing:-5px">46%</text>'
    g += '<text x="462" y="396" font-size="34" text-anchor="middle" style="font-weight:600">most loved</text><text x="738" y="396" font-size="34" text-anchor="middle" style="font-weight:600">most loved</text>'
    # ball with its shadow and flight marks
    g += '<g transform="translate(0,18)"><ellipse cx="664" cy="486" rx="24" ry="16" fill="var(--sh)"/><path d="M372 470C450 438 530 426 600 432" fill="none" stroke="var(--ball)" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 22"/><circle cx="640" cy="450" r="31" fill="var(--ball)"/><path d="M616 430C634 438 640 456 630 479M664 470C646 462 640 444 650 421" fill="none" stroke="#fff" stroke-width="5"/></g>'
    return page(fonts('family=Sora:wght@600;800'), css, canvas(g))


# ---------------------------------------------------------------- 64 folded city map
def foldmap():
    css = """
:root{--paper:#3a3550;--land:#f2ead6;--park:#bcd6a0;--water:#9cc7de;--road:#fffdf7;--hw:#f3b04a;--edge:#cfc4a8;--pin:#d62f2f;--ink:#2a2540;--blk:#e3d8bd}
text{font-family:"Figtree";font-weight:800;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    m = '<rect width="1200" height="640" fill="var(--land)"/>'
    r = random.Random(7)
    for i in range(16):
        for j in range(9):
            x, y = 16+i*76, 10+j*72
            m += f'<rect x="{x}" y="{y}" width="64" height="60" fill="var(--blk)"/>'
            if r.random() < .5: m += f'<path d="M{x+32} {y}v60" stroke="var(--land)" stroke-width="5"/>'
    m += '<path d="M-20 500C180 420 260 560 430 520S700 350 860 400S1100 560 1240 470V700H-20z" fill="var(--water)"/>'
    m += '<rect x="852" y="84" width="212" height="198" rx="26" fill="var(--park)"/><path d="M852 190C920 160 980 240 1064 200" fill="none" stroke="var(--road)" stroke-width="8"/>'
    m += '<g fill="none" stroke-linecap="round"><path d="M-20 60L560 300L1240 330" stroke="#d98f25" stroke-width="30"/><path d="M-20 60L560 300L1240 330" stroke="var(--hw)" stroke-width="22"/><path d="M720 -20L640 660" stroke="#d98f25" stroke-width="30"/><path d="M720 -20L640 660" stroke="var(--hw)" stroke-width="22"/><path d="M340 -20L440 660M-20 350H1240" stroke="var(--road)" stroke-width="16"/></g>'
    # four accordion panels, each skewed a little
    w = 286
    for k in range(4):
        x = 28 + k*w
        up = k % 2 == 0
        a, b = (0, 34) if up else (34, 0)
        pts = f'{x},{24+a} {x+w},{24+b} {x+w},{572+b} {x},{572+a}'
        g += f'<clipPath id="f{k}"><polygon points="{pts}"/></clipPath><g clip-path="url(#f{k})"><g transform="translate(0,{a}) skewY({math.degrees(math.atan((b-a)/w)):.3f}) translate(0,{-x*math.tan(math.atan((b-a)/w)):.2f}) ">'.replace('translate(0,-0.00) ', '')
        g += f'<g transform="translate(0,0)">{m}</g></g><polygon points="{pts}" fill="{"#fff" if up else "#2a2540"}" opacity="{.16 if up else .17}"/></g>'
    for yy in (206, 390):
        for k in range(4):
            x = 28 + k*w; a, b = (0, 34) if k % 2 == 0 else (34, 0)
            g += f'<path d="M{x} {yy+a}L{x+w} {yy+b}" stroke="var(--edge)" stroke-width="3"/>'
    # title label and pins
    g += '<g transform="translate(64,120)"><rect x="8" y="10" width="560" height="300" fill="#8e8568"/><rect width="560" height="300" fill="#fffdf7"/><rect width="560" height="18" fill="var(--pin)"/><text x="32" y="104" font-size="68" style="letter-spacing:-2px">Google Maps</text><text x="32" y="176" font-size="68" style="letter-spacing:-2px">Scraper Kit</text><text x="34" y="230" font-size="34" style="font-weight:600">673 stars, 3 open pull</text><text x="34" y="272" font-size="34" style="font-weight:600">requests, none merged</text></g>'
    for x, y, s in ((958, 206, 1.5), (804, 428, 1), (1086, 420, 1)):
        g += f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="4" cy="2" rx="18" ry="6" fill="#2a2540" opacity=".3"/><path d="M0 0C-14 -30 -34 -44 -34 -70a34 34 0 0 1 68 0C34 -44 14 -30 0 0z" fill="var(--pin)" stroke="#fff" stroke-width="4"/><circle cy="-70" r="12" fill="#fff"/></g>'
    return page(fonts('family=Figtree:wght@600;800'), css, canvas(g))


# ---------------------------------------------------------------- 65 recipe card
def recipe():
    css = """
:root{--paper:#f08f7e;--bo:#f6b3a5;--bo2:#4fb3ab;--card:#fff9ea;--rule:#a9cfd6;--red:#d8443a;--ink:#2d2a28;--pot:#2f9c93;--pot2:#237a73;--n8n:#ea4b71}
text{font-family:"Special Elite";fill:var(--ink)}
.h{font-family:"Sansita Swashed";font-weight:800}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    r = random.Random(3)
    for x, y, a in ((60, 60, 10), (300, 30, 120), (1140, 80, 60), (1160, 330, 200), (40, 560, 300), (900, 610, 20), (560, 615, 150), (30, 310, 80), (760, 18, 240)):
        c = 'var(--bo2)' if r.random() < .5 else 'var(--bo)'
        g += f'<path d="M-46 24C-30 -30 30 -30 46 24C28 4 -28 4 -46 24z" transform="translate({x},{y}) rotate({a}) scale(1.4)" fill="{c}"/>'
    g += '<g transform="rotate(-1.5 600 315)"><rect x="82" y="56" width="1060" height="536" rx="16" fill="#c96858"/><rect x="70" y="44" width="1060" height="536" rx="16" fill="var(--card)"/>'
    g += '<text class="h" x="106" y="134" font-size="80" style="fill:var(--red)">Self-hosted n8n</text><path d="M70 162H1130" stroke="var(--red)" stroke-width="5"/>'
    for i in range(7):
        g += f'<path d="M70 {218+i*52}H1130" stroke="var(--rule)" stroke-width="3"/>'
    for i, t in enumerate(('2 to 4 vCPU', '4 to 8 GB RAM', '40 to 80 GB SSD', '1 Docker Compose file', '1 Postgres')):
        g += f'<text x="106" y="{210+i*52}" font-size="37">{t}</text>'
    g += '<text x="106" y="470" font-size="37" style="fill:var(--red)">Set the encryption key first,</text><text x="106" y="522" font-size="37" style="fill:var(--red)">then boot. Back it up.</text>'
    # pot
    g += '<g transform="translate(906,396)"><path d="M-150 -60H150V50C150 96 118 116 80 116H-80C-118 116 -150 96 -150 50z" fill="var(--pot)" stroke="var(--ink)" stroke-width="6"/><rect x="-166" y="-84" width="332" height="30" rx="10" fill="var(--pot2)" stroke="var(--ink)" stroke-width="6"/><path d="M-150 -30h-34v34h34M150 -30h34v34h-34" fill="none" stroke="var(--ink)" stroke-width="13" stroke-linejoin="round"/>'
    g += icon('n8n', -66, -44, 132, 'var(--card)')
    g += '<path d="M-60 -112c-22 -22 22 -34 0 -60M0 -112c-22 -22 22 -34 0 -60M60 -112c-22 -22 22 -34 0 -60" fill="none" stroke="var(--ink)" stroke-width="8" stroke-linecap="round"/></g></g>'
    return page(fonts('family=Special+Elite&family=Sansita+Swashed:wght@800'), css, canvas(g))


# ---------------------------------------------------------------- 66 contact sheet, one letter per exposure
def film():
    css = """
:root{--paper:#eceae6;--film:#131313;--edge:#f08a1c;--w:#f5f2ec;--pen:#e3262e}
text{font-family:"Syne";font-weight:800;fill:var(--w)}
.e{font-family:"B612 Mono";font-weight:700;fill:var(--edge)}
"""
    T = [('#d9482b', '#f9e3c2'), ('#f2efe8', '#131313'), ('#2c6e63', '#f3d46b'), ('#e9b934', '#131313'), ('#3b3f8f', '#f6c7d2'), ('#c9c4b8', '#8b1d2c')]
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'

    def strip(y, word, x0, fw, fr0, seed):
        s = f'<rect x="-20" y="{y}" width="1240" height="226" fill="var(--film)"/>'
        for x in range(-10, 1220, 33):
            s += f'<rect x="{x}" y="{y+9}" width="17" height="23" rx="4" fill="var(--paper)"/><rect x="{x}" y="{y+194}" width="17" height="23" rx="4" fill="var(--paper)"/>'
        r = random.Random(seed)
        for i in range(-1, 8):
            x = x0 + i*(fw + 12); ok = 0 <= i < len(word)
            bg, fg = T[(i + seed) % 6] if ok else ('#2a2a2a', '#2a2a2a')
            s += f'<rect x="{x}" y="{y+42}" width="{fw}" height="142" fill="{bg}"/>'
            if ok: s += f'<text x="{x+fw/2}" y="{y+161}" font-size="{116 if word[i]==chr(77) else 138}" text-anchor="middle" style="fill:{fg}" transform="rotate({(i-2)*3} {x+fw/2} {y+113})">{word[i]}</text>'
        return s
    g += '<g transform="rotate(-2 600 150)">' + strip(26, 'HYPER', 110, 184, 0, 0) + '</g>'
    g += '<g transform="rotate(1.2 600 400)">' + strip(276, 'FRAMES', 42, 176, 5, 3) + '</g>'
    # grease pencil: circled exposure and an arrow
    g += '<path transform="translate(34,2)" d="M780 292C700 300 694 478 788 486C900 496 996 470 980 372C970 298 880 280 760 300" fill="none" stroke="var(--pen)" stroke-width="10" stroke-linecap="round"/>'
    g += '<text class="e" x="50" y="584" font-size="37" style="fill:#131313">HTML to video, directed by AI agents</text>'
    g += '<path d="M972 500l60 -8" stroke="var(--pen)" stroke-width="0"/>'
    return page(fonts('family=Syne:wght@800&family=B612+Mono:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 67 three coin-op washers
def laundromat():
    css = """
:root{--paper:#ff9c73;--tile:#f58a5e;--m:#fffaf2;--m2:#dfd6c8;--ink:#26203a;--n:#ea4b71;--z:#ff4f00;--k:#6d00cc;--glass:#bfe3ee;--wt:#8ccbe0;--fl:#3a3358}
text{font-family:"Baloo 2";font-weight:800;fill:var(--ink)}
.s{stroke:var(--ink);stroke-width:6;stroke-linejoin:round;stroke-linecap:round}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for x in range(0, 1200, 60):
        g += f'<path d="M{x} 0V590" stroke="var(--tile)" stroke-width="4"/>'
    for y in range(0, 600, 60):
        g += f'<path d="M0 {y}H1200" stroke="var(--tile)" stroke-width="4"/>'
    g += '<rect y="586" width="1200" height="44" fill="var(--fl)"/>'
    r = random.Random(5)
    for i, (n, c, p, u, mk) in enumerate((('n8n', 'n', '€20/mo', 'counts whole runs', 'n8n'), ('Zapier', 'z', '$19.99/mo', 'counts every step', 'zapier'), ('Make', 'k', '$9/mo', 'counts modules', None))):
        x = 40 + i*382; w = 356
        g += f'<rect class="s" x="{x}" y="36" width="{w}" height="554" rx="22" fill="var(--m)"/><path class="s" d="M{x} 164H{x+w}" fill="none"/>'
        g += f'<text x="{x+20}" y="120" font-size="56">{n}</text>'
        g += f'<rect class="s" x="{x+w-160}" y="62" width="142" height="76" rx="12" fill="var(--{c})"/><text x="{x+w-89}" y="{112}" font-size="{36 if len(p)<8 else 27}" text-anchor="middle" style="fill:#fff">{p}</text>'
        cx, cy = x + w/2, 344
        g += f'<circle class="s" cx="{cx}" cy="{cy}" r="150" fill="var(--m2)"/><circle class="s" cx="{cx}" cy="{cy}" r="120" fill="var(--glass)"/><clipPath id="w{i}"><circle cx="{cx}" cy="{cy}" r="117"/></clipPath><g clip-path="url(#w{i})">'
        g += f'<path d="M{cx-130} {cy+8}q32 -22 65 0t65 0t65 0t65 0V{cy+140}H{cx-130}z" fill="var(--wt)"/>'
        # load: units being counted
        N = (1, 4, 6)[i]
        pos = {1: [(0, 34, 62)], 4: [(-46, 20, 36), (34, 0, 36), (-10, 74, 36), (62, 64, 36)], 6: [(-64, 26, 27), (-6, 6, 27), (56, 24, 27), (-38, 78, 27), (20, 64, 27), (70, 78, 27)]}[N]
        for q, (a, b, R) in enumerate(pos):
            g += f'<path d="{blob(cx+a, cy+b, R, R*.86, 11*i+q, 8, .13)}" fill="var(--{c})" stroke="var(--ink)" stroke-width="5"/>'
            g += f'<path d="M{cx+a-R*.45:.0f} {cy+b-R*.1:.0f}q{R*.4:.0f} {-R*.4:.0f} {R*.8:.0f} 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
        for q in range(7):
            g += f'<circle cx="{cx+r.uniform(-96, 96):.0f}" cy="{cy+r.uniform(-70, 0):.0f}" r="{r.uniform(6, 13):.0f}" fill="#fff" opacity=".9"/>'
        g += '</g>'
        g += f'<rect class="s" x="{cx+126}" y="{cy-26}" width="26" height="52" rx="8" fill="var(--m)"/>'
        g += f'<text x="{cx}" y="556" font-size="40" text-anchor="middle">{u}</text>'
    return page(fonts('family=Baloo+2:wght@800'), css, canvas(g))


JOBS = {'diecut': diecut, 'opart': opart, 'rosettes': rosettes, 'comic': comic, 'tennis': tennis, 'foldmap': foldmap, 'recipe': recipe, 'film': film, 'laundromat': laundromat}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
