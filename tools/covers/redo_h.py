# Replacement covers for old posts, set H (posts hidden from Google). Same rules as redo_a.py.
import math, random, sys
from covers import page, render, svg
from redo_a import fonts, canvas, icon, blob


def T(x, y, s, t, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{s}" {extra}>{t}</text>'


# ---------------------------------------------------------------- 00 radar plotting sheet, risky contacts circled in grease pencil
def sonar():
    css = """
:root{--paper:#e3ecd9;--grid:#5f9478;--ink:#1d3a2e;--red:#d4351c}
text{font-family:"Martian Mono";fill:var(--ink)}
.h{font-family:"Hepta Slab";font-weight:800}
"""
    cx, cy = 822, 315
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for k in range(1, 9):
        g += f'<circle cx="{cx}" cy="{cy}" r="{k*36}" fill="none" stroke="var(--grid)" stroke-width="{2.4 if k % 4 == 0 else 1.1}"/>'
    for a in range(0, 360, 2):
        t = math.radians(a); r0 = 288; r1 = 302 if a % 10 else 310
        g += f'<path d="M{cx+r0*math.sin(t):.1f} {cy-r0*math.cos(t):.1f}L{cx+r1*math.sin(t):.1f} {cy-r1*math.cos(t):.1f}" stroke="var(--grid)" stroke-width="1.3"/>'
    for a in range(0, 180, 30):
        t = math.radians(a)
        g += f'<path d="M{cx+288*math.sin(t):.1f} {cy-288*math.cos(t):.1f}L{cx-288*math.sin(t):.1f} {cy+288*math.cos(t):.1f}" stroke="var(--grid)" stroke-width="1.1"/>'
    for n, a, r, bad in (('www', 18, 88, 0), ('mail', 78, 138, 0), ('shop', 318, 118, 0), ('blog', 212, 96, 0), ('cdn', 112, 232, 0), ('docs', 262, 216, 0), ('status', 342, 226, 0), ('staging', 46, 226, 1), ('old-admin', 188, 200, 1)):
        t = math.radians(a); x, y = cx + r*math.sin(t), cy - r*math.cos(t)
        g += f'<path d="M{x-8:.0f} {y-8:.0f}l16 16m0-16l-16 16" stroke="var(--ink)" stroke-width="3.4"/>'
        g += T(f'{x+15:.0f}', f'{y+7:.0f}', 21, n, 'style="font-weight:600;paint-order:stroke;stroke:var(--paper);stroke-width:7px"')
        if bad:
            w = 60 + len(n)*6; X = x + len(n)*6.4
            for j, (dx, dy) in enumerate(((0, 0), (5, -4))):
                g += f'<ellipse cx="{X+dx:.0f}" cy="{y+dy:.0f}" rx="{w+j*5}" ry="{36-j*3}" transform="rotate({-7+j*5} {X:.0f} {y:.0f})" fill="none" stroke="var(--red)" stroke-width="5.5" stroke-linecap="round"/>'
    g += T(52, 140, 66, 'SmartSubAI', 'class="h" style="letter-spacing:-3px"')
    g += T(54, 214, 27, 'Plots your subdomains,') + T(54, 252, 27, 'then marks the risky') + T(54, 290, 27, 'ones.')
    g += '<path d="M280 520h74" stroke="var(--red)" stroke-width="14"/><path d="M354 520l40 0" stroke="var(--red)" stroke-width="5" stroke-linecap="round"/><rect x="54" y="508" width="226" height="24" fill="var(--ink)"/>'
    g += T(54, 580, 22, 'DNS scan + AI risk notes')
    return page(fonts('family=Martian+Mono:wght@400;600&family=Hepta+Slab:wght@800'), css, canvas(g))


# ---------------------------------------------------------------- 03 copybook page
def copybook():
    css = """
:root{--paper:#fffdf6;--rule:#8fb6dd;--mar:#e0605a;--blue:#1c3f9e;--black:#22222a;--green:#14795a;--cover:#f3b63a}
.a{font-family:"Homemade Apple"}.b{font-family:"Nothing You Could Do"}.c{font-family:"La Belle Aurore"}
.t{font-family:"Andika";fill:var(--black)}
"""
    g = '<rect width="1200" height="630" fill="var(--cover)"/><rect x="40" y="0" width="1160" height="630" fill="var(--paper)"/>'
    for i in range(5):
        y = 62 + i*118
        g += f'<path d="M40 {y}H1200M40 {y+76}H1200" stroke="var(--rule)" stroke-width="2"/><path d="M40 {y+25}H1200M40 {y+51}H1200" stroke="var(--rule)" stroke-width="1.6" stroke-dasharray="9 8"/>'
    g += '<path d="M166 0V630" stroke="var(--mar)" stroke-width="3"/>'
    for y in (80, 315, 550):
        g += f'<circle cx="100" cy="{y}" r="19" fill="var(--cover)"/><path d="M83 {y-9}a19 19 0 0 1 34 0" fill="none" stroke="#c9921f" stroke-width="3"/>'
    g += '<text class="t" x="196" y="114" font-size="54" style="font-weight:700">Type it. Get it back handwritten.</text>'
    for i, (c, col, s, t) in enumerate((('a', 'blue', 46, 'My assignment, in blue ink'), ('b', 'black', 56, 'the same words, another hand'), ('c', 'green', 66, 'and another, on any paper you like'))):
        g += f'<text class="{c}" x="196" y="{231+i*118}" font-size="{s}" fill="var(--{col})">{t}</text>'
    g += '<text class="t" x="196" y="585" font-size="34">Free tool. Choose the ink and paper, then save a PDF.</text>'
    return page(fonts('family=Homemade+Apple&family=Nothing+You+Could+Do&family=La+Belle+Aurore&family=Andika:wght@400;700'), css, canvas(g))


# ---------------------------------------------------------------- 04 salon-hang gallery wall
def gallery():
    css = """
:root{--paper:#1f5c63;--wall2:#1a4e55;--gold:#d9a441;--gold2:#a87620;--mat:#f6f1e6;--ink:#17181a;--coral:#f2694a;--pink:#f4b6c2;--yel:#f4cd4e;--blue:#2f5fd0;--grn:#3f8f5a}
text{font-family:"Marcellus";fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/><rect y="560" width="1200" height="70" fill="var(--wall2)"/><rect y="552" width="1200" height="10" fill="var(--mat)"/>'

    def fr(x, y, w, h, art, dark=0):
        a, b = ('var(--ink)', '#000') if dark else ('var(--gold)', 'var(--gold2)')
        return (f'<rect x="{x+7}" y="{y+9}" width="{w}" height="{h}" fill="#143f45"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{a}"/><path d="M{x} {y+h}L{x+14} {y+h-14}H{x+w-14}V{y+14}L{x+w} {y}V{y+h}z" fill="{b}"/>'
                f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" fill="var(--mat)"/><svg x="{x+28}" y="{y+28}" width="{w-56}" height="{h-56}" viewBox="0 0 100 100" preserveAspectRatio="xMidYMid slice">{art}</svg>')
    sun = '<rect width="100" height="100" fill="var(--pink)"/><circle cx="50" cy="46" r="24" fill="var(--coral)"/><path d="M-30 74Q20 52 60 72T140 66V120H-30z" fill="var(--blue)"/><path d="M-30 88Q30 70 140 90V120H-30z" fill="var(--ink)"/>'
    vase = '<rect width="100" height="100" fill="var(--yel)"/><path d="M38 52h24l8 34q0 10-20 10t-20-10z" fill="var(--coral)"/><path d="M50 52V14M50 34Q34 30 30 16M50 40Q68 34 72 20" stroke="var(--grn)" stroke-width="5" fill="none"/><circle cx="50" cy="12" r="9" fill="var(--mat)"/><circle cx="29" cy="14" r="8" fill="var(--blue)"/><circle cx="73" cy="18" r="8" fill="var(--coral)"/>'
    cut = '<rect width="100" height="100" fill="var(--mat)"/><path d="M50 90C20 78 22 60 34 60C14 50 24 34 38 42C30 18 50 8 50 8C50 8 70 18 62 42C76 34 86 50 66 60C78 60 80 78 50 90z" fill="var(--blue)"/>'
    blk = '<rect width="100" height="100" fill="var(--grn)"/><rect x="10" y="12" width="42" height="36" fill="var(--yel)"/><rect x="52" y="48" width="38" height="40" fill="var(--pink)"/><circle cx="71" cy="30" r="17" fill="var(--ink)"/><path d="M10 88V48h42z" fill="var(--coral)"/>'
    eye = '<rect width="100" height="100" fill="var(--coral)"/><path d="M4 50Q50 8 96 50Q50 92 4 50z" fill="var(--mat)"/><circle cx="50" cy="50" r="19" fill="var(--ink)"/><circle cx="56" cy="44" r="5" fill="var(--mat)"/>'
    stripe = '<rect width="100" height="100" fill="var(--ink)"/>' + ''.join(f'<path d="M-20 {y}Q30 {y-22} 50 {y}T130 {y}" stroke="var(--yel)" stroke-width="5" fill="none"/>' for y in range(6, 110, 14))
    g += fr(566, 44, 300, 238, sun) + fr(896, 40, 190, 226, vase, 1) + fr(566, 312, 176, 210, cut, 1) + fr(772, 312, 220, 210, eye) + fr(1022, 296, 226, 226, blk) + fr(1112, 60, 180, 200, stripe)
    g += '<rect x="58" y="62" width="462" height="428" fill="#143f45"/><rect x="50" y="52" width="462" height="428" fill="var(--mat)"/>'
    g += T(84, 148, 82, 'Recraft') + T(84, 222, 30, 'Image model. Beat DALL·E') + T(84, 262, 30, 'and Midjourney on the') + T(84, 302, 30, 'Artificial Analysis benchmark.')
    g += T(84, 408, 35, 'Raised $30M') + '<circle cx="322" cy="396" r="13" fill="var(--coral)"/>'
    return page(fonts('family=Marcellus'), css, canvas(g))


# ---------------------------------------------------------------- 05 telegram with pasted strips
def teletype():
    css = """
:root{--paper:#5b6873;--form:#e6cf9c;--print:#7a4a26;--strip:#fbf8ee;--ink:#25232b}
text{font-family:"Xanh Mono";fill:var(--ink)}
.p{font-family:"Copse";fill:var(--print)}
"""
    r = random.Random(5)
    g = '<rect width="1200" height="630" fill="var(--paper)"/><g transform="rotate(-1.6 600 315)"><rect x="76" y="40" width="1060" height="562" fill="#46515a"/><rect x="66" y="28" width="1060" height="562" fill="var(--form)"/>'
    g += '<rect x="86" y="48" width="1020" height="522" fill="none" stroke="var(--print)" stroke-width="3"/><path d="M86 138H1106M86 498H1106M760 48V138" stroke="var(--print)" stroke-width="2"/>'
    g += T(112, 114, 58, 'Telegram', 'class="p"') + T(784, 84, 22, 'Received', 'class="p"') + T(784, 122, 30, '7 May 2025')
    y = 160
    for s, t in ((60, 'OPERATION SINDOOR'), (38, 'INDIA SAYS NINE LOCATIONS STRUCK'), (38, 'SAYS TERROR CAMPS WERE THE TARGETS'), (38, 'PAKISTANI MEDIA REPORT 26 CIVILIANS DEAD')):
        w = len(t)*s*.5 + 44; h = s*1.42; x = 112 + r.uniform(0, 10); a = r.uniform(-.7, .7)
        g += f'<g transform="rotate({a:.2f} {x} {y})"><rect x="{x+3:.0f}" y="{y+4:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#c3a870"/><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="var(--strip)"/>'
        g += T(f'{x+20:.0f}', f'{y+h*.7:.0f}', s, t) + '</g>'
        y += h + 17
    g += T(112, 546, 30, 'What each side said about the strikes', 'class="p"') + '</g>'
    return page(fonts('family=Xanh+Mono&family=Copse'), css, canvas(g))


# ---------------------------------------------------------------- 06 skyline, 244 windows, the lights going out
def notice():
    css = """
:root{--paper:#e8553a;--b1:#1b1e3c;--b2:#2a2f5a;--lit:#ffe08a;--off:#3c4272;--off2:#2a2e55;--cream:#fff3e0}
text{font-family:"Staatliches";fill:var(--cream)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    # blocks: x, cols, rows -> windows sum to 244
    B = [(0, 5, 6), (118, 4, 9), (214, 6, 3), (354, 4, 4), (450, 5, 6), (568, 4, 7), (664, 6, 5), (804, 3, 8), (878, 5, 4), (996, 4, 2), (1092, 4, 1)]
    n = sum(c*r for _, c, r in B); k = 0
    for j, (x, c, rw) in enumerate(B):
        w = c*22 + 8 if j < len(B)-1 else 110; h = rw*30 + 24; y = 630 - h
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="var(--{"b1" if j % 2 else "b2"})"/>'
        for a in range(c):
            for b in range(rw):
                lit = random.Random(j*91 + a*7 + b).random() < max(0, (x + a*22 - 250)/800)
                g += f'<rect x="{x+8+a*22}" y="{y+14+b*30}" width="13" height="18" fill="{"var(--lit)" if lit else ("var(--off)" if j % 2 else "var(--off2)")}" stroke="#4a5186" stroke-width="{0 if lit else 1}"/>'; k += 1
    assert k == 244, k
    g += T(50, 158, 150, 'Lights out') + T(54, 226, 52, "India's civil defence drill, 7 May 2025")
    g += T(54, 286, 40, '244 districts. One window each.')
    # siren horn
    g += '<g transform="translate(986,52)"><path d="M0 40L120 0V150L0 110z" fill="var(--cream)"/><rect x="-34" y="46" width="40" height="58" fill="var(--b1)"/><ellipse cx="120" cy="75" rx="20" ry="75" fill="var(--b1)"/><path d="M-14 104V190" stroke="var(--b1)" stroke-width="14"/></g>'
    return page(fonts('family=Staatliches'), css, canvas(g))


# ---------------------------------------------------------------- 07 ridgelines, day 2
def daypage():
    css = """
:root{--paper:#d9d7d0;--ink:#20211f}
text{font-family:"Bitter";fill:var(--ink)}
"""
    r = random.Random(8)
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for k in range(26):
        base = 336 + k*13; amp = 150*math.exp(-((k-7)/8)**2) + 16; pk = [(r.uniform(540, 1180), r.uniform(26, 95), r.uniform(.25, 1)) for _ in range(11)]
        pts = []
        for x in range(-6, 1212, 6):
            h = sum(a*math.exp(-abs(x-c)/w*1.15) for c, w, a in pk)
            h = h/1.7*amp*min(1, max(0.04, (x-330)/340)) + r.uniform(-1.6, 1.6)
            pts.append(f'{x} {base-h:.1f}')
        g += f'<path d="M-6 660L{"L".join(pts)}L1210 660z" fill="var(--paper)" stroke="var(--ink)" stroke-width="{2.6 if k % 5 == 0 else 1.5}" stroke-linejoin="round"/>'
    g += T(50, 146, 146, 'Day 2', 'style="font-weight:800;letter-spacing:-7px"')
    g += T(56, 226, 40, 'Operation Sindoor', 'style="font-weight:700"') + T(56, 270, 30, 'India and Pakistan, 8 May 2025')
    return page(fonts('family=Bitter:wght@400;700;800'), css, canvas(g))


# ---------------------------------------------------------------- 10 coin stacks to scale, 1 coin = $100M
def coins():
    css = """
:root{--paper:#d8cdf0;--c1:#d9783c;--c2:#a94f1e;--c3:#f3a66f;--ink:#2b1b4a;--shelf:#2b1b4a}
text{font-family:"Anek Latin";fill:var(--ink);font-weight:700}
"""
    r = random.Random(2)
    g = '<rect width="1200" height="630" fill="var(--paper)"/><rect y="520" width="1200" height="110" fill="var(--shelf)"/>'
    for cx, n, a, b in ((1058, 70, '$7B', 'full programme'), (842, 20, '$2B', 'paid out so far'), (626, 14, '$1.4B', 'climate loan')):
        for i in range(n):
            x = cx + r.uniform(-4, 4); y = 520 - i*5.6
            g += f'<rect x="{x-74:.1f}" y="{y-5.6:.1f}" width="148" height="5.6" fill="var(--{"c1" if i % 2 else "c2"})"/>'
        y = 520 - n*5.6
        g += f'<ellipse cx="{cx}" cy="{y:.0f}" rx="74" ry="13" fill="var(--c3)"/><ellipse cx="{cx}" cy="{y:.0f}" rx="54" ry="8" fill="none" stroke="var(--c2)" stroke-width="2.5"/>'
        g += f'<text x="{cx}" y="{y-26:.0f}" font-size="54" text-anchor="middle">{a}</text><text x="{cx}" y="562" font-size="26" text-anchor="middle" style="fill:var(--paper)">{b}</text>'
    g += T(50, 142, 92, 'IMF money', 'style="font-weight:800;letter-spacing:-3px"') + T(50, 226, 92, 'for Pakistan,', 'style="font-weight:800;letter-spacing:-3px"') + T(50, 310, 92, 'to scale', 'style="font-weight:800;letter-spacing:-3px"')
    g += T(52, 600, 26, 'One coin is $100 million. May 2025.', 'style="fill:var(--paper);font-weight:500"')
    return page(fonts('family=Anek+Latin:wght@500;700;800'), css, canvas(g))


# ---------------------------------------------------------------- 11 torn agreement
def tornpaper():
    css = """
:root{--paper:#8a3b34;--sheet:#f7f4ec;--fib:#ffffff;--ink:#231f20}
text{font-family:"Besley";fill:var(--ink)}
"""
    r = random.Random(19)
    cut = [(x, 288 + 26*math.sin(x/170) + r.uniform(-9, 9)) for x in range(96, 1112, 14)]
    top = 'M96 40H1104V' + f'{cut[-1][1]:.0f}L' + 'L'.join(f'{x} {y:.1f}' for x, y in reversed(cut)) + 'z'
    bot = 'M96 640H1104V' + f'{cut[-1][1]:.0f}L' + 'L'.join(f'{x} {y:.1f}' for x, y in reversed(cut)) + 'z'
    fib = 'M' + 'L'.join(f'{x} {y+r.uniform(8, 22):.1f}' for x, y in cut) + 'L' + 'L'.join(f'{x} {y-3:.1f}' for x, y in reversed(cut)) + 'z'
    body = T(150, 120, 38, 'India and Pakistan agreed to a') + T(144, 354, 170, 'Ceasefire', 'style="font-weight:800;letter-spacing:-7px"') + T(150, 468, 38, 'from 17:00 IST on 10 May 2025.') + T(150, 520, 38, 'Violations were reported within hours.')
    defs = f'<clipPath id="a"><path d="{top}"/></clipPath><clipPath id="b"><path d="{bot}"/></clipPath>'
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += f'<g transform="translate(-14,-12) rotate(-1.4 600 300)"><path d="{fib}" fill="#d9d2c2"/><path d="{top}" fill="var(--sheet)"/><g clip-path="url(#a)">{body}</g></g>'
    g += f'<g transform="translate(22,30) rotate(1.6 600 400)"><path d="{bot}" fill="var(--sheet)"/><g clip-path="url(#b)">{body}</g><path d="{fib}" fill="#e9e3d5"/></g>'
    return page(fonts('family=Besley:wght@400;800'), css, canvas(g, defs))


# ---------------------------------------------------------------- 12 linocut end grain, 4x compression
def woodcut():
    css = """
:root{--paper:#f1e7cf;--ink:#1f4d36}
text{font-family:"Grenze Gotisch";font-weight:700;fill:var(--ink)}
"""
    r = random.Random(12)

    def grain(x, y, w, h, n, seed):
        q = random.Random(seed); s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="var(--ink)"/>'
        for i in range(n):
            yy = y + h*(i + .9)/n; lw = h/n*q.uniform(.34, .56); a = h*(.2 - .012*i)
            for j in range(5):  # broken rings, flat-sided like a gouge cut
                x0 = x + 10 + (w-20)*j/5 + 3; x1 = x + 10 + (w-20)*(j+1)/5 - q.choice((0, 0, 5))
                f = lambda X: yy - a*math.sin(math.pi*(X-x)/w)
                m = (x0+x1)/2
                if f(m) > y + h*.02: s += f'<path d="M{x0:.0f} {max(y+lw, f(x0)):.1f}Q{m:.0f} {max(y+lw, 2*f(m)-(f(x0)+f(x1))/2):.1f} {x1:.0f} {max(y+lw, f(x1)):.1f}" stroke="var(--paper)" stroke-width="{lw:.1f}" fill="none"/>'
        return s
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += grain(60, 196, 430, 368, 15, 3) + grain(710, 472, 430, 92, 15, 3)
    g += '<path d="M540 352h64v-30l62 56-62 56v-30h-64z" fill="var(--ink)"/>'
    g += T(56, 142, 128, 'Superwood', 'style="letter-spacing:-2px"')
    g += T(636, 88, 46, 'Press timber to a quarter of its') + T(636, 138, 46, 'height. Its maker claims ten') + T(636, 188, 46, 'times the strength.')
    g += '<rect x="742" y="256" width="366" height="150" fill="var(--paper)"/>' + f'<text x="925" y="374" font-size="150" text-anchor="middle">4 to 1</text>'
    return page(fonts('family=Grenze+Gotisch:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 13 price-gun stickers piling up on a phone
def pricetag():
    css = """
:root{--paper:#f2f2f0;--lab:#ff9a1f;--lab2:#e07c00;--ink:#16161a;--ph:#2a2b31;--ph2:#43454d}
text{font-family:"Big Shoulders Stencil";font-weight:800;fill:var(--ink)}
.n{font-family:"Kumbh Sans";font-weight:600}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<g transform="rotate(9 900 330)"><rect x="706" y="-20" width="388" height="760" rx="62" fill="var(--ink)"/><rect x="698" y="-26" width="388" height="760" rx="62" fill="var(--ph)"/><rect x="728" y="6" width="168" height="168" rx="44" fill="var(--ph2)"/>'
    for x, y in ((776, 54), (848, 54), (776, 126)): g += f'<circle cx="{x}" cy="{y}" r="30" fill="var(--ink)"/><circle cx="{x}" cy="{y}" r="15" fill="var(--ph)"/>'
    g += icon('apple', 846, 190, 84, '#8b8d96') + '</g>'

    def lab(x, y, rot, t, b):
        w, h = 300, 118; top = f'M0 8' + ''.join(f'q12.5 -14 25 0' for _ in range(12)) + f'V{h-8}' + ''.join(f'q-12.5 14 -25 0' for _ in range(12)) + 'z'
        return f'<g transform="translate({x},{y}) rotate({rot})"><path d="{top}" fill="#0003" transform="translate(6,8)"/><path d="{top}" fill="var(--lab)"/><path d="M0 40H300" stroke="var(--lab2)" stroke-width="3" stroke-dasharray="10 7"/><text class="n" x="150" y="32" font-size="23" text-anchor="middle">{b}</text><text x="150" y="101" font-size="{58 if len(t) > 9 else 66}" text-anchor="middle">{t}</text></g>'
    g += lab(716, 512, -5, 'tariffs', 'plus') + lab(800, 392, 6, 'new design', 'plus') + lab(744, 300, -4, '$ ? ? ? ?', 'this fall')
    g += T(54, 178, 132, 'The next') + T(54, 294, 132, 'iPhone may') + T(54, 410, 132, 'cost more')
    g += T(58, 524, 30, 'Apple expects about $900 million', 'class="n"') + T(58, 564, 30, 'in tariff costs in a single quarter.', 'class="n"')
    return page(fonts('family=Big+Shoulders+Stencil:wght@800&family=Kumbh+Sans:wght@600'), css, canvas(g))


JOBS = {'sonar': sonar, 'copybook': copybook, 'gallery': gallery, 'teletype': teletype, 'notice': notice, 'daypage': daypage, 'coins': coins, 'tornpaper': tornpaper, 'woodcut': woodcut, 'pricetag': pricetag}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
