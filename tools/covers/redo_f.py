# Replacement covers for old posts, set F. Same rules as redo_a.py.
import math, random, sys
from covers import page, render, svg
from redo_a import fonts, canvas, icon, blob


# ---------------------------------------------------------------- 52 three lines out of one station
def transit():
    css = """
:root{--paper:#fbfaf6;--n:#ea4b71;--o:#f28c1b;--c:#0a7cc4;--ink:#101010}
text{font-family:"Hanken Grotesk";font-weight:700;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<g fill="none" stroke-width="24" stroke-linejoin="round">'
    g += '<path d="M40 374H380L500 254H1100" stroke="var(--n)"/><path d="M40 400H1100" stroke="var(--o)"/><path d="M40 426H380L500 546H1100" stroke="var(--c)"/></g>'
    g += '<rect x="176" y="352" width="46" height="96" rx="23" fill="#fff" stroke="var(--ink)" stroke-width="8"/><text x="199" y="330" font-size="36" text-anchor="middle">Your process</text>'

    def st(x, y, t):
        return f'<circle cx="{x}" cy="{y}" r="9" fill="var(--ink)"/><text x="{x}" y="{y-26}" font-size="32" text-anchor="middle" style="font-weight:600">{t}</text>'
    g += st(610, 254, 'Visual builder') + st(866, 254, 'Steps you can see')
    g += st(610, 400, 'Runs by itself') + st(866, 400, 'In your chat apps')
    g += st(630, 546, 'Hire a developer') + st(866, 546, 'Fits exactly')
    for y, c, t, L in ((254, 'n', 'n8n', 104), (400, 'o', 'OpenClaw', 170), (546, 'c', 'Custom', 144)):
        g += f'<rect x="{1166-L}" y="{y-31}" width="{L}" height="62" rx="8" fill="var(--{c})"/><text x="{1166-L/2}" y="{y+12}" font-size="33" text-anchor="middle" style="fill:{"#fff" if c!="o" else "#101010"}">{t}</text>'
    g += '<rect width="1200" height="168" fill="var(--ink)"/><text x="52" y="78" font-size="64" style="fill:#fff">n8n, OpenClaw or a custom agent?</text><text x="54" y="136" font-size="38" style="fill:#fff;font-weight:500">Choosing an automation line for a small business</text>'
    return page(fonts('family=Hanken+Grotesk:wght@500;600;700'), css, canvas(g))


# ---------------------------------------------------------------- 53 inner tube in the water: two patches, one leak
def tube():
    css = """
:root{--paper:#9fd8cb;--w2:#86c8ba;--t:#23262a;--t2:#3a3f45;--hi:#5b636b;--or:#f0692b;--pt:#15171a;--cream:#fff7e6;--ink:#12312c;--red:#d7263d}
text{font-family:"Anybody";font-weight:800;fill:var(--ink)}
"""
    cx, cy = 860, 350
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for i in range(5):
        g += f'<circle cx="{cx}" cy="{cy}" r="{300+i*70}" fill="none" stroke="var(--w2)" stroke-width="9"/>'
    g += (f'<circle cx="{cx+8}" cy="{cy+12}" r="206" fill="none" stroke="var(--w2)" stroke-width="92"/><circle cx="{cx}" cy="{cy}" r="206" fill="none" stroke="var(--t)" stroke-width="92"/>'
          f'<circle cx="{cx}" cy="{cy}" r="224" fill="none" stroke="var(--t2)" stroke-width="20"/><circle cx="{cx}" cy="{cy}" r="236" fill="none" stroke="var(--hi)" stroke-width="5" stroke-dasharray="180 60 320 90"/>')
    g += f'<path d="M{cx} {cy+162}v-52" stroke="#b9a15a" stroke-width="18"/><path d="M{cx} {cy+124}v-22" stroke="#7c6a34" stroke-width="22"/>'

    def patch(deg, rot):
        a = math.radians(deg); x, y = cx + 206*math.cos(a), cy + 206*math.sin(a)
        return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot})"><rect x="-64" y="-42" width="128" height="84" rx="36" fill="var(--or)"/><rect x="-52" y="-31" width="104" height="62" rx="28" fill="var(--pt)"/>'
                f'<path transform="rotate({-rot})" d="M-22 1l15 15l30 -32" fill="none" stroke="var(--cream)" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></g>')
    g += patch(-148, -52) + patch(148, 52)
    a = math.radians(-50); lx, ly = cx + 206*math.cos(a), cy + 206*math.sin(a)
    g += f'<path d="M{lx-28:.0f} {ly+6:.0f}l17 -14l12 15l22 -15" fill="none" stroke="var(--red)" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    r = random.Random(3)
    for i in range(15):
        t = i/14; rr = 7 + 14*t*r.uniform(.7, 1.2)
        bx, by = lx + 22 + 96*t + r.uniform(-30, 30)*t, ly - 34 - 112*t + r.uniform(-14, 14)
        g += f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{rr:.0f}" fill="var(--cream)" stroke="var(--ink)" stroke-width="4"/>'
    g += '<text x="56" y="140" font-size="78" textLength="440" lengthAdjust="spacingAndGlyphs">OpenClaw</text><text x="56" y="226" font-size="78" textLength="380" lengthAdjust="spacingAndGlyphs">2026.8.1</text>'
    g += '<text x="58" y="396" font-size="35" style="font-weight:600">Patched: secret egress</text><text x="58" y="450" font-size="35" style="font-weight:600">Patched: browser pairing</text><text x="58" y="504" font-size="33" style="fill:#a5162b">Still leaking: ClawHub skills</text>'
    return page(fonts('family=Anybody:wght@600;800'), css, canvas(g))


# ---------------------------------------------------------------- 54 the bill as an exploded burger
def burger():
    css = """
:root{--paper:#cdbdf2;--ink:#2a1640;--bun:#e79a3c;--bi:#f7d79a;--let:#69b53c;--pat:#6b3320;--pat2:#4d2214;--ch:#ffc928;--w:#fff9ec}
text{font-family:"Bagel Fat One";fill:var(--ink)}
.s{stroke:var(--ink);stroke-width:6;stroke-linejoin:round;stroke-linecap:round}
"""
    x0, x1 = 500, 860
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += f'<path class="s" d="M{x0} 158C{x0} 60 {x0+90} 24 680 24S{x1} 60 {x1} 158C{x1} 174 {x0} 174 {x0} 158z" fill="var(--bun)"/>'
    for a, b, r in ((578, 92, 20), (640, 58, -10), (706, 78, 30), (766, 62, -20), (800, 112, 15), (668, 116, 0), (736, 124, -25), (560, 132, 40)):
        g += f'<ellipse cx="{a}" cy="{b}" rx="11" ry="6" fill="var(--w)" transform="rotate({r} {a} {b})"/>'
    # skills: a thin lettuce leaf
    d = f'M{x0-16} 226' + ''.join('q24 -28 49 0' for _ in range(8)) + 'q14 22 -10 26' + ''.join('q-24 30 -47 2' if i % 2 else 'q-24 26 -47 -2' for i in range(8)) + 'z'
    g += f'<path class="s" d="{d}" fill="var(--let)"/>'
    # tokens: the patty is most of the bill
    g += f'<rect class="s" x="{x0-6}" y="304" width="{x1-x0+12}" height="138" rx="34" fill="var(--pat)"/>'
    for i in range(16):
        rr = random.Random(i); g += f'<circle cx="{rr.uniform(x0+20, x1-20):.0f}" cy="{rr.uniform(352, 424):.0f}" r="{rr.uniform(4,8):.0f}" fill="var(--pat2)"/>'
    g += f'<path class="s" d="M{x0-18} 296H{x1+18}L{x1-70} 330L{x1-120} 376L{x1-170} 330H{x0+110}L{x0+70} 354L{x0+30} 326z" fill="var(--ch)"/>'
    # server: bottom bun
    g += f'<path class="s" d="M{x0} 506H{x1}V546C{x1} 584 {x1-40} 592 {x1-70} 592H{x0+70}C{x0+40} 592 {x0} 584 {x0} 546z" fill="var(--bun)"/><path d="M{x0+5} 519H{x1-5}" stroke="var(--bi)" stroke-width="18"/>'
    for y, a, b in ((232, 'Skills', '$0 to $10'), (372, 'Tokens', '$30 to $70'), (548, 'Server', '$10 to $25')):
        g += f'<path d="M892 {y}H930" stroke="var(--ink)" stroke-width="6" stroke-linecap="round"/><text x="946" y="{y-2}" font-size="46">{a}</text><text x="946" y="{y+42}" font-size="40">{b}</text>'
    g += '<text x="52" y="134" font-size="84">What</text><text x="52" y="222" font-size="84">OpenClaw</text><text x="52" y="310" font-size="84">costs</text>'
    g += '<rect x="46" y="408" width="396" height="164" rx="26" fill="var(--ink)"/><text x="74" y="486" font-size="58" style="fill:var(--ch)">$40 to $105</text><text x="76" y="542" font-size="37" style="fill:var(--w)">a month, regular use</text>'
    return page(fonts('family=Bagel+Fat+One'), css, canvas(g))


# ---------------------------------------------------------------- 55 two kings and a joker
def cards():
    css = """
:root{--paper:#1e3f7d;--p2:#183468;--card:#fffdf6;--ink:#17181a;--clay:#c9603c;--red:#c9202b;--pur:#5a2d91;--yel:#f4b823;--sh:#122a58}
text{font-family:"Playfair Display";font-weight:800;fill:var(--ink)}
"""
    r = random.Random(1)
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for _ in range(1500):
        g += f'<path d="M{r.uniform(0, 1200):.0f} {r.uniform(0, 630):.0f}l4 2" stroke="var(--p2)" stroke-width="2"/>'

    def card(x, y, rot, inner):
        return f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-128" y="-192" width="272" height="400" rx="22" fill="var(--sh)"/><rect x="-136" y="-200" width="272" height="400" rx="22" fill="var(--card)" stroke="#d9d3c4" stroke-width="3"/>{inner}</g>'

    def corner(t, c, f=64):
        s = f'<text x="-118" y="-136" font-size="{f}" style="fill:{c}">{t}</text>'
        return s + f'<g transform="rotate(180)">{s}</g>'
    a = corner('K', 'var(--clay)') + icon('claude', -72, -72, 144, 'var(--clay)')
    b = corner('K', 'var(--ink)') + icon('opencode', -64, -64, 128, 'var(--ink)')
    o = 'stroke="var(--ink)" stroke-width="5" stroke-linejoin="round"'
    j = (corner('Joker', 'var(--pur)', 38)
         + f'<path d="M-58 34C-104 10 -108 -46 -74 -74C-66 -40 -40 -30 -22 -24L20 -26L34 -26C54 -30 78 -44 82 -78C114 -42 106 12 62 34z" fill="var(--red)" {o}/>'
         + f'<path d="M-24 -20C-28 -60 -10 -92 14 -104C12 -70 26 -42 36 -22L22 34H-20z" fill="var(--yel)" {o}/>'
         + f'<circle cx="-74" cy="-82" r="11" fill="var(--yel)" {o}/><circle cx="14" cy="-114" r="11" fill="var(--red)" {o}/><circle cx="82" cy="-88" r="11" fill="var(--yel)" {o}/>'
         + f'<path d="M-46 56C-46 110 -20 132 2 132S50 110 50 56z" fill="#f1c9a5" {o}/><path d="M-62 32H66V58H-62z" fill="var(--pur)" {o}/><circle cx="-16" cy="80" r="5.5" fill="var(--ink)"/><circle cx="20" cy="80" r="5.5" fill="var(--ink)"/><path d="M-18 100q20 20 40 0" fill="none" stroke="var(--ink)" stroke-width="5" stroke-linecap="round"/>')
    g += card(612, 344, -13, a) + card(806, 316, 0, b) + card(1014, 344, 13, j)
    g += ''.join(f'<text x="52" y="{y}" font-size="70" style="fill:{c}">{t}</text>' for t, y, c in (('Claude', 132, 'var(--card)'), ('Code', 204, 'var(--card)'), ('OpenCode', 296, 'var(--card)'), ('OpenClaw', 388, 'var(--yel)')))
    g += '<text x="54" y="504" font-size="37" style="fill:var(--card);font-weight:600">Two play the same</text><text x="54" y="552" font-size="37" style="fill:var(--card);font-weight:600">game. One doesn\'t.</text>'
    return page(fonts('family=Playfair+Display:wght@600;800'), css, canvas(g))


# ---------------------------------------------------------------- 57 cut-out letters
def ransom():
    css = ":root{--paper:#d6d3cb}\n"
    r = random.Random(21)
    F = {'Abril Fatface': .70, 'Bebas Neue': .46, 'Rubik Mono One': .86, 'Playfair Display': .72, 'Courier Prime': .62, 'Anton': .52, 'Ultra': .92, 'Lobster': .60, 'Archivo Black': .78, 'Rozha One': .70}
    C = [('#fff', '#111'), ('#111', '#fff'), ('#d4261f', '#fff'), ('#f5cd2a', '#111'), ('#f1e3c6', '#22303f'), ('#2757a8', '#fff'), ('#f3b6c4', '#111'), ('#1c7a58', '#fff6dc'), ('#e8e4da', '#111')]
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for y, a in ((210, 4), (430, -3)):
        g += f'<path d="M-20 {y}H1220" stroke="#c4c0b6" stroke-width="5" transform="rotate({a} 600 {y})"/><path d="M-20 {y+5}H1220" stroke="#e6e3dc" stroke-width="5" transform="rotate({a} 600 {y})"/>'
    g += '<path d="M430 0V630" stroke="#c4c0b6" stroke-width="5"/><path d="M436 0V630" stroke="#e6e3dc" stroke-width="5"/>'
    last = lf = None
    for txt, y, size, x0, wmax in (('FaKe sKiLLs', 166, 148, 46, 1108), ('tOoK yOuR', 336, 148, 70, 1060), ('SSH kEyS', 506, 148, 46, 900)):
        pick = []
        for ch in txt:
            if ch == ' ': pick.append(None); continue
            k = r.choice([f for f in F if f != lf]); c = r.choice([q for q in C if q != last]); last, lf = c, k
            s = size*(.60 if k in ('Rubik Mono One', 'Ultra') else .74 if k == 'Archivo Black' else .86)
            pick.append((ch, k, c, s, s*F[k]*(.72 if ch in 'iL' else 1) + 24))
        tot = sum(34 if p is None else p[4] + 4 for p in pick); q = min(1, wmax/tot); x = x0
        for p in pick:
            if p is None: x += 34*q; continue
            ch, k, c, s, w = p; s *= q; w *= q
            h = size*q*.98 + r.uniform(-6, 12); dy = r.uniform(-8, 8); rot = r.uniform(-6, 6)
            j = lambda: r.uniform(-5, 5)
            cx, cy = x + w/2, y - size*.36 + dy
            pts = [(x+j(), cy-h/2+j()), (x+w+j(), cy-h/2+j()), (x+w+j(), cy+h/2+j()), (x+j(), cy+h/2+j())]
            P = lambda o, u: ' '.join(f'{a+o:.0f},{b+u:.0f}' for a, b in pts)
            g += (f'<g transform="rotate({rot:.1f} {cx:.0f} {cy:.0f})"><polygon points="{P(5, 7)}" fill="#a5a198"/><polygon points="{P(0, 0)}" fill="{c[0]}"/>'
                  f'<text x="{cx:.0f}" y="{cy + s*.35:.0f}" font-size="{s:.0f}" text-anchor="middle" style="font-family:\'{k}\';font-weight:{700 if k=="Courier Prime" else 900 if k=="Playfair Display" else 400};fill:{c[1]}">{ch}</text></g>')
            x += w + 4*q
    g += '<g transform="rotate(-1.5 800 580)"><rect x="440" y="558" width="724" height="56" fill="#a5a198" transform="translate(5,7)"/><rect x="440" y="558" width="724" height="56" fill="#fff"/><text x="802" y="597" font-size="35" text-anchor="middle" style="font-family:\'Courier Prime\';font-weight:700">skills.sh campaign: 1.7M installs</text></g>'
    q = '&'.join('family=' + f.replace(' ', '+') for f in F if f not in ('Courier Prime', 'Playfair Display')) + '&family=Courier+Prime:wght@700&family=Playfair+Display:wght@900'
    return page(fonts(q), css, canvas(g))


JOBS = {'transit': transit, 'tube': tube, 'burger': burger, 'cards': cards, 'ransom': ransom}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
