# Replacement covers for old posts, set I (posts hidden from Google). Same rules as redo_a.py.
import math, random, sys
from covers import page, render, svg
from redo_a import fonts, canvas, icon, CDN
from redo_h import T


# ---------------------------------------------------------------- 14 care label sewn on a strap
def carelabel():
    css = """
:root{--paper:#2c3036;--rib:#23262b;--rib2:#363b42;--lab:#f5f3ee;--ink:#1a1a1c;--thr:#b8ff3c}
text{font-family:"Asap Condensed";fill:var(--ink);font-weight:500}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for i, y in enumerate(range(0, 630, 14)):
        g += f'<path d="M0 {y}H1200" stroke="var(--rib)" stroke-width="6"/>'
        for x in range(-10 + (i % 2)*14, 1210, 28): g += f'<rect x="{x}" y="{y+4}" width="16" height="6" rx="3" fill="var(--rib2)"/>'
    g += '<g transform="rotate(-2 600 315)"><rect x="106" y="54" width="1000" height="532" fill="#15171a"/><rect x="98" y="44" width="1000" height="532" fill="var(--lab)"/>'
    for y in range(58, 566, 24): g += f'<path d="M112 {y}v13M1084 {y}v13" stroke="var(--thr)" stroke-width="5"/>'
    g += T(160, 146, 96, 'Whoop 5.0', 'style="font-weight:800;letter-spacing:-2px"') + T(160, 200, 40, 'Read before upgrading')

    def row(y, sym, a, b):
        return f'<path d="M160 {y-51}H1036" stroke="var(--ink)" stroke-width="2"/><g transform="translate(160,{y-34})" fill="none" stroke="var(--ink)" stroke-width="5" stroke-linejoin="round">{sym}</g>' + T(290, y, 46, a, 'style="font-weight:800"') + T(290, y+44, 38, b)
    tub = '<path d="M0 8L12 66H76L88 8M0 16Q11 4 22 16T44 16T66 16T88 16"/>'
    tri = '<path d="M44 2L86 70H2z"/><path d="M16 12L72 78M72 12L16 78"/>'
    sq = '<rect x="8" y="2" width="72" height="72"/><circle cx="44" cy="38" r="28"/><circle cx="44" cy="38" r="3" fill="var(--ink)"/>'
    g += row(278, tub, 'More than 12 months left', 'Upgrade is free') + row(390, sq, 'Less than 12 months left', 'Extend by 12 months, or pay $49 once') + row(502, tri, 'Already paid?', 'Whoop says it will refund you')
    return page(fonts('family=Asap+Condensed:wght@500;800'), css, canvas(g + '</g>'))


# ---------------------------------------------------------------- 16 facts panel
def nutrition():
    css = """
:root{--paper:#ff6f91;--w:#fff;--k:#111;--c:#ffd23f;--c2:#f2b705}
text{font-family:"Inter Tight";fill:var(--k);font-weight:500}
.b{font-weight:900}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<rect x="654" y="22" width="500" height="586" fill="var(--w)" stroke="var(--k)" stroke-width="5"/>'
    g += T(676, 96, 72, 'Safety Facts', 'class="b" style="letter-spacing:-3px"') + '<path d="M676 112H1132" stroke="var(--k)" stroke-width="2"/>'
    g += T(676, 148, 28, 'Refreshed on an ongoing basis') + T(676, 184, 28, 'Serving size', 'class="b"') + '<text x="1132" y="184" font-size="28" text-anchor="end" class="b">1 model</text>'
    g += '<rect x="676" y="200" width="456" height="20" fill="var(--k)"/>'
    for i, (a, b) in enumerate((('Harmful content', 'can it be coaxed'), ('Jailbreaks', 'does it resist'), ('Hallucinations', 'does it invent facts'))):
        y = 262 + i*92
        g += T(676, y, 36, a, 'class="b"') + f'<text x="1132" y="{y}" font-size="36" text-anchor="end" class="b">Tested</text>' + T(706, y+34, 26, b) + f'<path d="M676 {y+48}H1132" stroke="var(--k)" stroke-width="2"/>'
    g += '<rect x="676" y="524" width="456" height="10" fill="var(--k)"/>' + T(676, 564, 22, 'Scores come from OpenAI, testing its own') + T(676, 590, 22, 'models.')
    g += ''.join(T(52, 132+i*92, 92, t, 'class="b" style="letter-spacing:-5px"') for i, t in enumerate(('OpenAI puts', 'a label on', 'its models')))
    # cereal loops
    r = random.Random(3)
    for x, y in ((96, 478), (206, 540), (310, 464), (420, 548), (520, 480), (150, 600), (366, 620)):
        c = r.choice(('--c', '--w', '--c')); g += f'<g transform="rotate({r.randint(-30, 30)} {x} {y})"><ellipse cx="{x+4}" cy="{y+6}" rx="46" ry="38" fill="none" stroke="var(--k)" stroke-width="26"/><ellipse cx="{x}" cy="{y}" rx="46" ry="38" fill="none" stroke="var({c})" stroke-width="24"/></g>'
    return page(fonts('family=Inter+Tight:wght@500;900'), css, canvas(g))


# ---------------------------------------------------------------- 17 cinema ticket strip
def ticket():
    css = """
:root{--paper:#14342b;--t:#f7c6a3;--t2:#ef8f6b;--ink:#7a1330}
text{font-family:"Limelight";fill:var(--ink)}
.s{font-family:"Antic Slab";font-weight:400}
"""
    def tk(x, y, w, h, c, body):
        n = int(h//26); e = lambda X, s: ''.join(f'<circle cx="{X}" cy="{y+13+i*h/n:.0f}" r="8" fill="var(--paper)"/>' for i in range(n))
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="var(--{c})"/><rect x="{x+24}" y="{y+16}" width="{w-48}" height="{h-32}" fill="none" stroke="var(--ink)" stroke-width="4"/><rect x="{x+32}" y="{y+24}" width="{w-64}" height="{h-48}" fill="none" stroke="var(--ink)" stroke-width="1.5"/>{e(x, 0)}{e(x+w, 1)}{body}'
    g = '<rect width="1200" height="630" fill="var(--paper)"/><g transform="rotate(-6 600 315)">'
    side = lambda x, y: f'<text transform="translate({x},{y}) rotate(-90)" font-size="40" text-anchor="middle">No. 0053</text>'
    g += tk(150, -196, 900, 270, 't2', '') + tk(150, 556, 900, 270, 't2', '<text x="600" y="640" font-size="60" text-anchor="middle">Moonvalley</text>')
    g += tk(150, 86, 900, 458, 't', f'<path d="M270 120V510M930 120V510" stroke="var(--ink)" stroke-width="3" stroke-dasharray="4 10" stroke-linecap="round"/>{side(240, 315)}<text transform="translate(962,315) rotate(90)" font-size="40" text-anchor="middle">14 investors</text>'
            '<text x="600" y="196" font-size="66" text-anchor="middle">Moonvalley</text><text x="600" y="366" font-size="176" text-anchor="middle">$53M</text><path d="M330 400H870" stroke="var(--ink)" stroke-width="3"/>'
            '<text class="s" x="600" y="450" font-size="42" text-anchor="middle">raised to make video with AI,</text><text class="s" x="600" y="498" font-size="42" text-anchor="middle">with a model called Marey</text>')
    return page(fonts('family=Limelight&family=Antic+Slab'), css, canvas(g + '</g>'))


# ---------------------------------------------------------------- 19 fridge magnets
def magnets():
    css = """
:root{--paper:#dfe5e8;--door:#eef2f3;--seam:#b9c4c9;--ink:#26323a;--r:#e23b3b;--b:#2477d4;--y:#f2b90f;--g:#2fa05a;--o:#f07b22;--note:#fff7c9}
.m{font-family:"Titan One"}text{fill:var(--ink)}
.h{font-family:"Gochi Hand"}
"""
    r = random.Random(21)
    g = '<rect width="1200" height="630" fill="var(--door)"/><rect y="0" width="1200" height="70" fill="var(--paper)"/><rect y="66" width="1200" height="7" fill="var(--seam)"/><rect x="1128" y="104" width="30" height="420" rx="15" fill="var(--seam)"/><rect x="1122" y="100" width="30" height="420" rx="15" fill="#fff" stroke="var(--seam)" stroke-width="2"/>'
    def word(t, x, y, s):
        out = ''
        for ch in t:
            if ch == ' ': x += s*.36; continue
            w = s*{'i': .34, 'l': .36, 't': .5, 'r': .52, 'm': .98, 'w': .98, 'R': .72}.get(ch, .67); a = r.uniform(-8, 8); dy = r.uniform(-7, 7); c = word.c[word.i % 5]; word.i += 1
            at = f'class="m" font-size="{s}" text-anchor="middle" transform="translate({x+w/2:.0f},{y+dy:.0f}) rotate({a:.0f})"'
            out += f'<text {at} style="fill:#aab6bb" dx="4" dy="6">{ch}</text><text {at} style="fill:var(--{c})">{ch}</text>'; x += w
        return out
    word.c = 'rbgyo'; word.i = 0
    g += word('Rewrite it', 54, 226, 148) + word('like a human', 54, 378, 148)
    g += '<g transform="rotate(2 300 520)"><rect x="66" y="446" width="520" height="150" fill="#c9d1d4"/><rect x="60" y="440" width="520" height="150" fill="#fff"/></g><circle cx="320" cy="446" r="17" fill="var(--r)"/>' + '<g transform="rotate(2 300 520)"><text x="84" y="508" font-size="32" style="font-family:\'Azeret Mono\'">Furthermore, it is</text><text x="84" y="556" font-size="32" style="font-family:\'Azeret Mono\'">important to note that</text><path d="M78 497H440M78 545H520" stroke="var(--r)" stroke-width="5"/></g>'
    g += '<g transform="rotate(-3 840 520)"><rect x="646" y="446" width="430" height="150" fill="#c9d1d4"/><rect x="640" y="440" width="430" height="150" fill="var(--note)"/><text class="h" x="666" y="506" font-size="41">A free Python tool for</text><text class="h" x="666" y="558" font-size="41">bloggers does it.</text></g><circle cx="850" cy="444" r="17" fill="var(--b)"/>'
    return page(fonts('family=Titan+One&family=Gochi+Hand&family=Azeret+Mono'), css, canvas(g))


# ---------------------------------------------------------------- 21 shut shop
def shutter():
    css = """
:root{--paper:#f0c9b0;--front:#8e2f4f;--front2:#6d203a;--sh:#c9cdd0;--sh2:#a4aaaf;--sh3:#e2e5e7;--ink:#2a1520;--cream:#fff4e2;--pave:#b98f78}
text{font-family:"Rozha One";fill:var(--cream)}
.n{font-family:"Overlock";font-weight:900;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for j, y in enumerate(range(0, 560, 40)):
        for x in range(-60 + (j % 2)*50, 1200, 100): g += f'<rect x="{x}" y="{y}" width="97" height="37" fill="#e8b89b"/>'
    g += '<rect y="560" width="1200" height="70" fill="var(--pave)"/><path d="M0 562H1200M180 562L150 630M480 562L470 630M780 562L790 630M1060 562L1090 630" stroke="#96705b" stroke-width="4"/>'
    g += '<rect x="90" y="26" width="1020" height="536" fill="var(--front)"/><rect x="90" y="26" width="1020" height="14" fill="var(--front2)"/><rect x="90" y="152" width="1020" height="12" fill="var(--front2)"/>'
    g += '<text x="600" y="130" font-size="104" text-anchor="middle">von.dev</text>'
    g += '<rect x="130" y="180" width="940" height="382" fill="var(--sh)"/>'
    for y in range(180, 548, 23): g += f'<rect x="130" y="{y}" width="940" height="5" fill="var(--sh2)"/><rect x="130" y="{y+5}" width="940" height="4" fill="var(--sh3)"/>'
    g += '<rect x="130" y="544" width="940" height="18" fill="var(--sh2)"/><rect x="560" y="534" width="80" height="22" rx="4" fill="var(--ink)"/>'
    g += '<g transform="rotate(-3 520 350)"><rect x="262" y="222" width="520" height="286" fill="#8d9398"/><rect x="254" y="214" width="520" height="286" fill="var(--cream)"/><text class="n" x="290" y="352" font-size="168" style="font-family:\'Rozha One\'">404</text><text class="n" x="292" y="414" font-size="35">The free AI coding IDE is gone.</text><text class="n" x="292" y="462" font-size="35">Here is what we know.</text>'
    g += '<rect x="236" y="206" width="70" height="26" fill="#e9d9a8" transform="rotate(-38 270 218)"/><rect x="724" y="206" width="70" height="26" fill="#e9d9a8" transform="rotate(38 760 218)"/></g>'
    for i, (x, y, a) in enumerate(((842, 470, 10), (900, 500, -14), (880, 528, 4))): g += f'<g transform="rotate({a} {x} {y})"><rect x="{x}" y="{y}" width="112" height="52" fill="#fff" stroke="var(--sh2)" stroke-width="2"/><path d="M{x} {y}l56 30l56-30" fill="none" stroke="var(--sh2)" stroke-width="2"/></g>'
    return page(fonts('family=Rozha+One&family=Overlock:wght@900'), css, canvas(g))


# ---------------------------------------------------------------- 22 billboard nobody drives past
def billboard():
    css = """
:root{--paper:#8fd3d1;--sun:#fff0b8;--m1:#d9704a;--m2:#b9502f;--sand:#f1c27a;--road:#4b4550;--bb:#fffbee;--ink:#3a2030;--grn:#3f7d58}
text{font-family:"Paytone One";fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/><circle cx="1010" cy="150" r="76" fill="var(--sun)"/>'
    g += '<path d="M0 420V330H60L90 270H250L280 330H360V420z" fill="var(--m1)"/><path d="M0 420V352H130L150 300H200L230 420zM840 420L870 320H1010L1030 280H1130L1160 340H1200V420z" fill="var(--m2)"/><rect y="412" width="1200" height="218" fill="var(--sand)"/>'
    g += '<path d="M1120 412L1136 412L1010 630H560z" fill="var(--road)"/>'
    for a, b in ((.1, .2), (.32, .47), (.62, .84)): 
        f = lambda t: (1128 - 343*t, 412 + 218*t); (x, y), (u, v) = f(a), f(b)
        g += f'<path d="M{x-1.5-6*a:.0f} {y:.0f}L{x+1.5+6*a:.0f} {y:.0f}L{u+1.5+6*b:.0f} {v:.0f}L{u-1.5-6*b:.0f} {v:.0f}z" fill="var(--sun)"/>'
    g += '<path d="M210 360V560M430 360V570M650 360V560" stroke="var(--ink)" stroke-width="15"/><rect x="76" y="46" width="744" height="338" fill="var(--ink)"/><rect x="88" y="58" width="720" height="314" fill="var(--bb)"/><rect x="70" y="384" width="756" height="12" fill="var(--m2)"/>'
    g += T(120, 170, 90, 'Great product.', 'style="letter-spacing:-3px"') + T(120, 264, 90, 'No traffic.', 'style="letter-spacing:-3px"') + T(122, 334, 32, 'Why a business needs digital marketing')
    def cac(x, y, s): return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="var(--grn)" stroke-linecap="round" stroke-width="30"><path d="M0 0V-170M0 -60H-46V-118M0 -40H46V-96"/></g>'
    g += cac(926, 484, .78) + cac(64, 590, 1) + cac(1100, 600, 1.15)
    return page(fonts('family=Paytone+One'), css, canvas(g))


# ---------------------------------------------------------------- 24 transistor radio
def radio():
    css = """
:root{--paper:#3aa6a0;--body:#f6e7cf;--body2:#e2cdaa;--brn:#4a2c22;--dial:#4a2c22;--lit:#ffe9b8;--red:#e8412c}
text{font-family:"Gantari";font-weight:700;fill:var(--lit)}
.h{font-family:"Oleo Script";fill:var(--brn)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/><path d="M250 96V50Q250 24 280 24H920Q950 24 950 50V96" fill="none" stroke="var(--brn)" stroke-width="16"/>'
    g += '<rect x="64" y="96" width="1072" height="500" rx="44" fill="#26837e"/><rect x="56" y="84" width="1072" height="500" rx="44" fill="var(--body)"/><rect x="56" y="520" width="1072" height="64" rx="32" fill="var(--body2)"/><rect x="56" y="506" width="1072" height="44" fill="var(--body)"/>'
    g += '<rect x="98" y="122" width="988" height="190" rx="18" fill="var(--dial)"/>'
    st = (('bluesky', 'Bluesky'), ('mastodon', 'Mastodon'), ('threads', 'Threads'), ('', 'Nostr'), ('rss', 'RSS'))
    for i in range(101):
        x = 130 + i*9.24; h = 30 if i % 10 == 0 else (19 if i % 5 == 0 else 11)
        g += f'<path d="M{x:.1f} 288v-{h}" stroke="var(--lit)" stroke-width="2.4"/>'
    for i, (ic, n) in enumerate(st):
        x = 222 + i*185
        if ic: g += f'<image href="{CDN}{ic}.svg" x="{x-22}" y="140" width="44" height="44" style="filter:invert(1) sepia(1) saturate(1.6) brightness(1.02)"/>'
        g += f'<text x="{x}" y="{228 if ic else 200}" font-size="{30 if ic else 34}" text-anchor="middle">{n}</text>'
    g += '<rect x="958" y="240" width="8" height="64" fill="var(--red)"/>'
    for a in range(8):
        for b in range(15): g += f'<circle cx="{122+b*23}" cy="{350+a*23}" r="7" fill="var(--brn)"/>'
    g += T(492, 426, 94, 'Openvibe', 'class="h"') + T(496, 476, 31, 'Four open networks,', 'style="fill:var(--brn)"') + T(496, 516, 31, 'and now RSS news too', 'style="fill:var(--brn)"')
    g += '<circle cx="1000" cy="440" r="86" fill="var(--brn)"/>' + ''.join(f'<path d="M1000 440m{80*math.cos(t):.1f} {80*math.sin(t):.1f}l{10*math.cos(t):.1f} {10*math.sin(t):.1f}" stroke="var(--body2)" stroke-width="4"/>' for t in [math.pi*k/18 for k in range(36)]) + '<circle cx="1000" cy="440" r="58" fill="var(--red)"/><path d="M1000 440L1036 404" stroke="var(--lit)" stroke-width="9" stroke-linecap="round"/>'
    return page(fonts('family=Gantari:wght@700&family=Oleo+Script:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 27 twenty sticks, thirteen of them tax
def warningpack():
    css = """
:root{--paper:#c9c3a5;--pack:#5d5b3f;--pack2:#4a4831;--w:#fbf9f2;--tip:#cf8f4e;--tax:#b3121d;--ink:#24231a}
text{font-family:"Pragati Narrow";font-weight:700;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for i in range(20):
        x = 602 + i*27; t = i < 13
        g += f'<rect x="{x}" y="{96 if t else 128}" width="24" height="300" rx="3" fill="var(--{"tax" if t else "w"})"/><rect x="{x}" y="{96 if t else 128}" width="24" height="84" rx="3" fill="{"#7d0b14" if t else "var(--tip)"}"/>'
    g += '<path d="M588 258L1156 258V606H588z" fill="var(--pack)"/><path d="M588 258H1156V272H588z" fill="var(--pack2)"/><rect x="612" y="300" width="520" height="280" fill="var(--w)"/>'
    g += T(636, 384, 78, 'About two thirds', 'style="letter-spacing:-1px"') + T(636, 462, 78, 'of the price is tax') + T(638, 520, 33, '13 of these 20 sticks, if tax is 65%.') + T(638, 560, 33, 'Reported range: 60 to 70%.')
    g += ''.join(T(50, 148+i*104, 108, t, 'style="letter-spacing:-2px"') for i, t in enumerate(('Cigarettes in', 'India to cost', '25–40% more')))
    g += T(54, 452, 40, 'New excise from 1 February 2026:') + T(54, 500, 40, '₹2,050 to ₹8,500 per 1,000 sticks.')
    g += '<path d="M54 560H250" stroke="var(--w)" stroke-width="24"/><path d="M250 560H330" stroke="var(--tip)" stroke-width="24"/><path d="M40 560q8-12 16-12v24q-10 0-16-12z" fill="var(--ink)"/>'
    return page(fonts('family=Pragati+Narrow:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 34 painted doorways, one per portal
def arches():
    css = """
:root{--paper:#fbd9c5;--fl:#2f6b4f;--fl2:#fff3e4;--ink:#33203f;--a:#f25f3a;--b:#f7a13b;--c:#7a4fb0;--d:#ef86a6;--e:#2c8c8a;--sky:#bfe6ee}
text{font-family:"Grandstander";font-weight:700;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for j in range(5):
        y0, y1 = 500 + 130*(j/5)**1.5, 500 + 130*((j+1)/5)**1.5
        for i in range(-14, 15):
            f = lambda k, y: 600 + k*(62 + (y-500)*.62)
            if (i + j) % 2: g += f'<path d="M{f(i, y0):.0f} {y0:.1f}L{f(i+1, y0):.0f} {y0:.1f}L{f(i+1, y1):.0f} {y1:.1f}L{f(i, y1):.0f} {y1:.1f}z" fill="var(--fl)"/>'
            else: g += f'<path d="M{f(i, y0):.0f} {y0:.1f}L{f(i+1, y0):.0f} {y0:.1f}L{f(i+1, y1):.0f} {y1:.1f}L{f(i, y1):.0f} {y1:.1f}z" fill="var(--fl2)"/>'
    for cx, cs, n in ((170, 'abd', 'Staff'), (457, 'cde', 'Clients'), (743, 'edb', 'Vendors'), (1030, 'dac', 'Stock')):
        for k, c in enumerate((*cs, 'sky')):
            R = 124 - k*25; top = 238 + 124
            g += f'<path d="M{cx-R} 502V{top}A{R} {R} 0 0 1 {cx+R} {top}V502z" fill="var(--{c})"/>'
        g += f'<circle cx="{cx+14}" cy="370" r="15" fill="#fff6cf"/><path d="M{cx-49} 502V466Q{cx-20} 440 {cx+4} 462T{cx+49} 452V502z" fill="var(--fl)"/>'
        g += f'<rect x="{cx-74}" y="514" width="148" height="52" rx="26" fill="var(--ink)"/><text x="{cx}" y="551" font-size="34" text-anchor="middle" style="fill:var(--fl2)">{n}</text>'
    g += '<text x="600" y="112" font-size="88" text-anchor="middle" style="font-weight:800;letter-spacing:-2px">Build the portal yourself</text><text x="600" y="176" font-size="42" text-anchor="middle">What low-code costs for staff and for clients</text>'
    return page(fonts('family=Grandstander:wght@700;800'), css, canvas(g))


# ---------------------------------------------------------------- 35 rating arrows, the post's own figures
def energylabel():
    css = """
:root{--paper:#0b3c8c;--w:#fff;--k:#0c1a33;--g1:#0c9a4a;--g2:#5fb53a;--g3:#c9d32b;--g4:#ffe11a;--g5:#fbb615}
text{font-family:"Mukta";font-weight:700;fill:var(--k)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/><rect x="520" y="34" width="644" height="562" fill="var(--w)"/>'
    rows = (('LED lighting', 'g1', 400), ('Smart heating and cooling', 'g2', 400), ('Occupancy sensors', 'g3', 400), ('Temperature sensors', 'g4', 400), ('Inventory tracking', 'g5', 400))
    for i, (n, c, w) in enumerate(rows):
        y = 64 + i*74
        g += f'<path d="M548 {y}H{548+w}L{548+w+32} {y+30}L{548+w} {y+60}H548z" fill="var(--{c})"/>' + T(566, y+41, 32, n)
    g += '<path d="M548 446H1136" stroke="var(--k)" stroke-width="3"/>' + T(548, 556, 108, '8%', 'style="font-weight:800;letter-spacing:-4px"') + T(726, 506, 31, 'off heating and cooling bills') + T(726, 544, 31, 'in US homes (ENERGY STAR)')
    g += '<path d="M1136 138V198H1040L1008 168L1040 138z" fill="var(--k)"/><text x="1084" y="179" font-size="30" text-anchor="middle" style="fill:#fff">start</text>'
    g += ''.join(T(48, 150+i*104, 104, t, 'style="fill:#fff;font-weight:800;letter-spacing:-3px"') for i, t in enumerate(('Smart kit,', 'smaller', 'bills')))
    g += ''.join(T(50, 496+i*42, 34, t, 'style="fill:#fff"') for i, t in enumerate(('What small businesses', 'can really save')))
    return page(fonts('family=Mukta:wght@700;800'), css, canvas(g))


JOBS = {'carelabel': carelabel, 'nutrition': nutrition, 'ticket': ticket, 'magnets': magnets, 'shutter': shutter, 'billboard': billboard, 'radio': radio, 'warningpack': warningpack, 'arches': arches, 'energylabel': energylabel}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
