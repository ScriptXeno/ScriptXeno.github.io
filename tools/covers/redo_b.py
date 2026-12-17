# Replacement covers for old posts, set B. Same rules as redo_a.py.
import math, random, sys
from covers import page, render, svg
from redo_a import fonts, canvas, icon, blob


# ---------------------------------------------------------------- 18 redacted file, the title is what the censor missed
def redacted():
    css = """
:root{--paper:#eceae3;--ink:#17171a;--red:#b3261e}
.l{position:absolute;left:54px;right:-40px;height:88px;display:flex;align-items:center;gap:20px;white-space:nowrap;font:400 84px/1 "Special Elite";color:var(--ink)}
.l i{display:block;height:74px;background:var(--ink);border-radius:3px 2px 4px 2px;flex:none;transform:skewX(-1deg)}
.s{font-size:34px;height:44px;gap:12px}.s i{height:34px}
"""
    def row(top, parts, small=False):
        h = ''.join(f'<i style="width:{p}px;margin-top:{(k*7)%5-2}px"></i>' if isinstance(p, int) else f'<span>{p}</span>' for k, p in enumerate(parts))
        return f'<div class="l{" s" if small else ""}" style="top:{top}px">{h}</div>'
    b = row(30, ['You are', 210, 'created by', 320, 96, 180], True)
    b += row(90, [300, 'Leaked', 420, 200])
    b += row(192, ['LLM', 560, 110, 260])
    b += row(294, [130, 'system', 300, 460])
    b += row(396, [420, 'prompts', 190, 220])
    b += row(500, ['Claude', 240, 'ChatGPT', 130, 88, 'Perplexity', 200], True)
    b += row(552, [380, 'Notion AI', 160, 260, 'never say', 150], True)
    return page(fonts('family=Special+Elite'), css, b)


# ---------------------------------------------------------------- 23 Indian matchbox label, with a spent match
def matchbox():
    css = """
:root{--paper:#14306b;--red:#d92b1f;--yel:#f9c51c;--cream:#fdf0cf;--navy:#14306b;--grn:#1c8a4a}
text{font-family:"Rubik";text-anchor:middle}
.h{font-family:"Rammetto One"}
"""
    g = '<rect width="1200" height="630" fill="var(--navy)"/>'
    for x in range(30, 1200, 38):
        g += f'<circle cx="{x}" cy="22" r="11" fill="var(--yel)"/><circle cx="{x}" cy="608" r="11" fill="var(--yel)"/>'
    for y in range(60, 600, 37):
        g += f'<circle cx="22" cy="{y}" r="11" fill="var(--yel)"/><circle cx="1178" cy="{y}" r="11" fill="var(--yel)"/>'
    g += '<rect x="44" y="44" width="1112" height="542" fill="var(--cream)"/><rect x="54" y="54" width="1092" height="522" fill="var(--red)"/>'
    # sunburst clipped to label
    rays = ''
    for i in range(0, 48, 2):
        a, b = math.pi*2*i/48, math.pi*2*(i+1)/48
        rays += f'<path d="M600 300L{600+900*math.cos(a):.0f} {300+900*math.sin(a):.0f}L{600+900*math.cos(b):.0f} {300+900*math.sin(b):.0f}z" fill="var(--yel)"/>'
    g += f'<g clip-path="url(#c)">{rays}</g>'
    # centre medallion
    pet = ''.join(f'<ellipse cx="600" cy="112" rx="34" ry="56" fill="var(--grn)" stroke="var(--cream)" stroke-width="5" transform="rotate({i*22.5} 600 300)"/>' for i in range(16))
    g += pet + '<circle cx="600" cy="300" r="182" fill="var(--cream)"/><circle cx="600" cy="300" r="168" fill="var(--navy)"/>'
    # spent match: straight stick, curled black head, smoke
    g += ('<g transform="rotate(24 600 300)"><rect x="590" y="262" width="20" height="196" fill="#e8c58a"/><path d="M590 262h20v-26c0 -18 -2 -34 8 -52l-18 6c-10 20 -10 44 -10 72z" fill="#2a211c"/>'
          '<path d="M618 184c-4 -26 -30 -30 -34 -8c-2 18 4 24 10 30z" fill="#0e0b0a"/></g>')
    g += '<path d="M640 190C612 172 664 156 640 138" fill="none" stroke="var(--cream)" stroke-width="7" stroke-linecap="round"/>'
    # side panels
    for x, a, b in ((232, '12', 'months'), (968, 'Go', 'ChatGPT')):
        g += f'<rect x="{x-146}" y="178" width="292" height="244" rx="30" fill="var(--navy)" stroke="var(--cream)" stroke-width="7"/>'
        if a == '12':
            g += f'<text x="{x}" y="322" class="h" font-size="150" fill="var(--yel)">12</text><text x="{x}" y="388" class="h" font-size="46" fill="var(--cream)">months</text>'
        else:
            g += f'<text x="{x}" y="248" class="h" font-size="46" fill="var(--cream)">ChatGPT</text><text x="{x}" y="384" class="h" font-size="140" fill="var(--yel)">Go</text>'
    g += '<rect x="250" y="66" width="700" height="80" rx="12" fill="var(--navy)"/><text x="600" y="127" class="h" font-size="58" fill="var(--yel)">FREE IN INDIA</text>'
    g += '<rect x="250" y="482" width="700" height="80" rx="12" fill="var(--cream)"/><text x="600" y="537" font-size="41" font-weight="800" fill="var(--red)">Offer ended 21 January 2026</text>'
    return page(fonts('family=Rammetto+One&family=Rubik:wght@800'), css, canvas(g, '<clipPath id="c"><rect x="54" y="54" width="1092" height="522"/></clipPath>'))


# ---------------------------------------------------------------- 15 container doors
def container():
    css = """
:root{--paper:#1f6a86;--lo:#17546b;--hi:#2c8099;--bar:#c9cfd0;--bar2:#8d9698;--wh:#f3f1e8;--dark:#0e2f3c;--yel:#f2b91d}
text{font-family:"Stardos Stencil";font-weight:700;fill:var(--wh)}
.n{font-family:"Share Tech Mono";font-weight:400}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for x in range(0, 1200, 60):
        g += f'<rect x="{x}" width="14" height="630" fill="var(--lo)"/><rect x="{x+14}" width="5" height="630" fill="var(--hi)"/>'
    g += '<rect x="594" width="12" height="630" fill="var(--dark)"/>'
    # flat label plates welded on the doors
    g += '<rect y="0" width="1200" height="26" fill="var(--dark)"/><rect y="604" width="1200" height="26" fill="var(--dark)"/>'
    def bar(x):
        s = f'<rect x="{x+9}" y="0" width="24" height="630" fill="var(--lo)"/><rect x="{x}" y="0" width="24" height="630" fill="var(--bar)"/><rect x="{x+15}" y="0" width="9" height="630" fill="var(--bar2)"/>'
        for y in (44, 300, 556):
            s += f'<rect x="{x-15}" y="{y}" width="54" height="30" rx="4" fill="var(--bar2)"/><circle cx="{x-5}" cy="{y+15}" r="5" fill="var(--dark)"/><circle cx="{x+29}" cy="{y+15}" r="5" fill="var(--dark)"/>'
        return s
    g += bar(64) + bar(520) + bar(656) + bar(1112)
    # handles
    for x, d in ((532, -1), (668, 1)):
        g += f'<path d="M{x} 452h{d*150}" stroke="var(--bar)" stroke-width="20" stroke-linecap="round"/><rect x="{x+d*150-18}" y="430" width="36" height="46" rx="5" fill="var(--yel)"/>'
    # stencilled name across both doors, bars pass over nothing important
    g += '<rect x="112" y="104" width="384" height="158" fill="var(--paper)"/><rect x="704" y="104" width="384" height="158" fill="var(--paper)"/>'
    g += '<text x="304" y="226" font-size="124" text-anchor="middle" textLength="364" lengthAdjust="spacingAndGlyphs">docker</text>'
    g += '<text x="896" y="226" font-size="124" text-anchor="middle" textLength="372" lengthAdjust="spacingAndGlyphs">mailserver</text>'
    g += icon('docker', 150, 322, 108, 'var(--wh)')
    g += '<text x="280" y="372" font-size="42">v17.0.0</text><text x="280" y="412" font-size="30">MIT licence</text>'
    for i, (a, b) in enumerate((('SMTP', 'in'), ('IMAP', 'in'), ('POP3', 'off'))):
        g += f'<text x="760" y="{340 + i*44}" font-size="38">{a}</text><text x="1074" y="{340 + i*44}" font-size="38" text-anchor="end">{ {"in": "out of the box", "off": "off by default"}[b]}</text>' if False else ''
    g += '<text x="724" y="344" font-size="38">SMTP, IMAP: on</text><text x="724" y="392" font-size="38">POP3: off</text>'
    g += '<text x="304" y="546" font-size="36" text-anchor="middle">One Compose file</text><text x="896" y="546" font-size="36" text-anchor="middle">Your own mail</text>'
    return page(fonts('family=Stardos+Stencil:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 40 airline safety card
def safetycard():
    css = """
:root{--paper:#2aa7b8;--card:#f5f8f7;--ink:#10343d;--skin:#e9b58f;--shirt:#ef7d32;--grey:#c7d3d4;--pale:#dceff1;--red:#d8231f;--grn:#1f9a52;--scr:#3c5f69}
text{font-family:"Overpass";font-weight:800;fill:var(--ink)}
.o{stroke:var(--ink);stroke-width:5;stroke-linejoin:round;stroke-linecap:round}
"""
    def panel(x, n, inner, bad):
        mk = (f'<circle cx="{x+300}" cy="516" r="38" fill="var(--red)"/><path d="M{x+285} 501l30 30M{x+315} 501l-30 30" stroke="#fff" stroke-width="10" stroke-linecap="round"/>' if bad else
              f'<circle cx="{x+300}" cy="516" r="38" fill="var(--grn)"/><path d="M{x+282} 517l13 14l25 -28" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
        return (f'<rect x="{x}" y="196" width="344" height="364" rx="16" fill="var(--pale)" class="o"/>'
                f'<circle cx="{x+42}" cy="238" r="27" fill="var(--ink)"/><text x="{x+42}" y="250" font-size="34" text-anchor="middle" style="fill:#fff">{n}</text>'
                f'<g transform="translate({x},196)">{inner}</g>{mk}')
    person = lambda x, y, c='var(--shirt)': (f'<g transform="translate({x},{y})"><path d="M-46 150c0 -60 14 -88 46 -88s46 28 46 88z" fill="{c}" class="o"/>'
                                            '<circle cx="0" cy="26" r="33" fill="var(--skin)" class="o"/><path d="M-33 20c0 -34 66 -38 66 0c-20 4 -40 -4 -46 -14c-4 8 -10 12 -20 14z" fill="var(--ink)" stroke="none"/></g>')
    laptop = lambda x, y, inner='': (f'<g transform="translate({x},{y})"><rect x="0" y="0" width="132" height="90" rx="8" fill="var(--scr)" class="o"/>{inner}<path d="M-16 90h164l10 18h-184z" fill="var(--grey)" class="o"/></g>')
    # 1: agent left alone with the bank card
    a = laptop(106, 118, '<rect x="26" y="22" width="80" height="50" rx="6" fill="#f2c230" class="o" stroke-width="4"/><path d="M28 40h76" stroke="var(--ink)" stroke-width="9"/>')
    a += '<g transform="translate(222,60) scale(1.8)"><path d="M0 0l0 46l13 -12l9 20l11 -5l-9 -19l17 -2z" fill="#fff" class="o" style="stroke-width:3"/></g>'
    a += '<path d="M40 226h264" class="o"/><path d="M62 226v92M282 226v30" class="o"/>'
    a += '<g transform="translate(150,252)"><path d="M0 70V16h46V2M0 16h-40" class="o" fill="none"/><rect x="-44" y="10" width="96" height="14" rx="7" fill="var(--shirt)" class="o"/><path d="M-40 10V-22" class="o"/></g>'
    # 2: letter with a hidden note
    b = ('<path d="M54 120L172 46L290 120V262H54z" fill="#fff" class="o"/><rect x="92" y="84" width="160" height="120" fill="#fff" class="o"/>'
         '<path d="M112 108h86M112 128h118" class="o" stroke-width="6"/><rect x="106" y="144" width="132" height="34" fill="var(--red)"/><path d="M116 161h88" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
         '<path d="M54 124L172 206L290 124V262H54z" fill="var(--grey)" class="o"/>')
    # 3: person watching
    c = person(94, 92) + laptop(168, 132, '<path d="M40 24l0 46l13 -12l9 20l11 -5l-9 -19l17 -2z" fill="#fff" class="o" stroke-width="4"/>')
    c += '<path d="M36 242h282M58 242v70M292 242v24" class="o"/>'
    c += '<path d="M128 116c14 -2 24 2 34 10" class="o" fill="none" stroke-dasharray="2 13"/>'
    g = '<rect width="1200" height="630" fill="var(--paper)"/><rect x="34" y="30" width="1132" height="570" rx="30" fill="var(--card)"/>'
    g += '<text x="70" y="104" font-size="60">Are AI browser agents safe?</text>'
    g += '<text x="70" y="158" font-size="34" style="font-weight:600">Comet, Atlas and PleaseFix: keep them away from money for now</text>'
    g += panel(70, 1, a, True) + panel(428, 2, b, True) + panel(786, 3, c, False)
    return page(fonts('family=Overpass:wght@600;800'), css, canvas(g))


# ---------------------------------------------------------------- 44 motel key fob against a house key
def keys():
    css = """
:root{--paper:#f4b9a7;--pink2:#e79c87;--fob:#0f7c7d;--fob2:#0a5f61;--cream:#fff3df;--brass:#d9a336;--brass2:#a9761c;--steel:#c8ced1;--steel2:#8f999e;--red:#c8372d;--red2:#98231c;--ink:#2b1d1a}
text{fill:var(--ink)}
.y{font-family:"Yellowtail"}.b{font-family:"Outfit";font-weight:700}
"""
    def key(c1, c2, cut):
        # bow left, blade right, drawn in a 420x140 box
        blade = f'M132 52H400L420 70L400 90H372l-12 {cut[0]}l-16 {-cut[0]+2}h-18l-14 {cut[1]}l-18 {-cut[1]}h-22l-12 {cut[2]}l-18 {-cut[2]}H132z'
        bow = 'M74 0a70 70 0 1 0 0.1 0zM52 46a22 22 0 1 1 -0.1 0z'
        return (f'<g transform="translate(6,9)" fill="{c2}"><path d="{blade}"/><path d="{bow}" fill-rule="evenodd"/></g><path d="{blade}" fill="{c1}"/>'
                f'<path d="{bow}" fill="{c1}" fill-rule="evenodd"/><path d="M140 66H392" stroke="{c2}" stroke-width="6"/>')
    g = '<rect width="1200" height="630" fill="var(--paper)"/><path d="M600 0H1200V630H520z" fill="var(--cream)"/>'
    # left: motel fob
    g += f'<g transform="translate(168,64) rotate(14)">{key("var(--brass)", "var(--brass2)", (16, 26, 14))}</g>'
    g += '<g transform="translate(290,382) rotate(-7)"><path d="M-228 8L-150 -112H150L228 8L150 124H-150z" transform="translate(7,10)" fill="var(--pink2)"/><path d="M-228 8L-150 -112H150L228 8L150 124H-150z" fill="var(--fob)" stroke="var(--fob)" stroke-width="24" stroke-linejoin="round"/><path d="M-214 8L-142 -100H142L214 8L142 112H-142z" fill="none" stroke="var(--cream)" stroke-width="5" stroke-linejoin="round"/>'
    g += '<text class="y" x="0" y="-8" font-size="88" text-anchor="middle" style="fill:var(--cream)">Claude</text><text class="y" x="0" y="70" font-size="88" text-anchor="middle" style="fill:var(--cream)">Cowork</text></g><circle cx="196" cy="316" r="13" fill="var(--paper)"/><circle cx="196" cy="234" r="80" fill="none" stroke="var(--steel2)" stroke-width="9"/>'
    g += '<text class="b" x="264" y="592" font-size="38" text-anchor="middle">Hosted: they run the place</text>'
    # right: house key on a plain ring with a paper tag
    g += f'<g transform="translate(690,84) rotate(-6)">{key("var(--steel)", "var(--steel2)", (24, 12, 28))}<path d="M74 -12a82 82 0 1 0 .1 0zM52 46a22 22 0 1 1 -.1 0z" fill="var(--red)" fill-rule="evenodd"/></g>'
    g += '<circle cx="724" cy="232" r="54" fill="none" stroke="var(--steel2)" stroke-width="9"/>'
    g += '<g transform="translate(874,384) rotate(5)"><path d="M-190 -72L-226 -30V36L-190 78H220V-72z" transform="translate(7,10)" fill="#ead9bd"/><path d="M-190 -72L-226 -30V36L-190 78H220V-72z" fill="#fffdf7" stroke="var(--ink)" stroke-width="5" stroke-linejoin="round"/><circle cx="-188" cy="4" r="13" fill="var(--cream)" stroke="var(--ink)" stroke-width="5"/>'
    g += '<text class="b" x="20" y="28" font-size="76" text-anchor="middle" style="font-weight:800;letter-spacing:-2px">OpenClaw</text></g><path d="M720 284C716 330 664 330 686 372" fill="none" stroke="var(--ink)" stroke-width="5"/>'
    g += '<text class="b" x="870" y="592" font-size="38" text-anchor="middle">Self-hosted: you lock up</text>'
    return page(fonts('family=Yellowtail&family=Outfit:wght@700;800'), css, canvas(g))


# ---------------------------------------------------------------- 28 arcade claw machine
def clawmachine():
    css = """
:root{--paper:#ff5c8a;--pink2:#d93d6b;--glass:#2b1a5c;--back:#3a2579;--yel:#ffd23c;--cyan:#35c7d8;--wh:#fff6ea;--ink:#1a0f38;--steel:#d5d9e6;--steel2:#9aa0ba;--grn:#48c06b;--or:#ff8a3c}
text{font-family:"Bungee"}
.o{stroke:var(--ink);stroke-width:6;stroke-linejoin:round;stroke-linecap:round}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<rect x="56" y="150" width="1088" height="366" rx="14" fill="var(--glass)" class="o"/><path d="M62 156H1138V360H62z" fill="var(--back)"/>'
    g += '<path d="M56 182H1144" stroke="var(--steel2)" stroke-width="14"/>'
    # marquee
    g += '<rect x="36" y="22" width="1128" height="118" rx="20" fill="var(--ink)"/>'
    for x in range(64, 1150, 42):
        g += f'<circle cx="{x}" cy="40" r="7" fill="{"var(--yel)" if (x//42)%2 else "var(--wh)"}"/><circle cx="{x}" cy="122" r="7" fill="{"var(--wh)" if (x//42)%2 else "var(--yel)"}"/>'
    g += '<text x="600" y="106" font-size="68" text-anchor="middle" fill="var(--cyan)" textLength="1010" lengthAdjust="spacingAndGlyphs">OPENCLAW AI AGENT</text>'
    # prizes: mail, calendar, chat, terminal, folder, browser globe
    def mail(x, y, r): return f'<g transform="translate({x},{y}) rotate({r})"><rect x="-74" y="-50" width="148" height="100" rx="10" fill="var(--wh)" class="o"/><path d="M-72 -44L0 14L72 -44" fill="none" class="o"/></g>'
    def cal(x, y, r): return f'<g transform="translate({x},{y}) rotate({r})"><rect x="-58" y="-58" width="116" height="120" rx="12" fill="var(--wh)" class="o"/><path d="M-58 -24v-22a12 12 0 0 1 12 -12h92a12 12 0 0 1 12 12v22z" fill="var(--or)" class="o"/><path d="M-30 -72v24M30 -72v24" class="o" stroke-width="9"/><path d="M-32 4h14M-6 4h14M20 4h14M-32 32h14M-6 32h14" class="o" stroke-width="11"/></g>'
    def chat(x, y, r): return f'<g transform="translate({x},{y}) rotate({r})"><path d="M-78 -8c0 -66 156 -66 156 0c0 44 -50 56 -90 50l-40 26l4 -36c-18 -8 -30 -20 -30 -40z" fill="var(--grn)" class="o"/><circle cx="-34" cy="-8" r="8" fill="var(--ink)"/><circle cx="0" cy="-8" r="8" fill="var(--ink)"/><circle cx="34" cy="-8" r="8" fill="var(--ink)"/></g>'
    def term(x, y, r): return f'<g transform="translate({x},{y}) rotate({r})"><rect x="-78" y="-56" width="156" height="112" rx="14" fill="var(--ink)" stroke="var(--cyan)" stroke-width="7"/><path d="M-48 -22l26 22l-26 22M0 26h40" fill="none" stroke="var(--cyan)" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></g>'
    def folder(x, y, r): return f'<g transform="translate({x},{y}) rotate({r})"><path d="M-80 -50h56l16 20h88v84H-80z" fill="var(--yel)" class="o"/><path d="M-80 -8H80" class="o"/></g>'
    g += cal(150, 450, -12) + folder(300, 462, 8) + chat(452, 452, -8) + term(790, 456, 7) + mail(946, 462, -10) + cal(1070, 456, 10) + folder(640, 480, -4)
    # cable, claw and the caught letter
    g += '<rect x="548" y="168" width="104" height="30" rx="8" fill="var(--yel)" class="o"/><path d="M600 198V262" stroke="var(--steel)" stroke-width="12"/>'
    g += mail(600, 372, 9)
    g += '<rect x="560" y="240" width="80" height="42" rx="12" fill="var(--steel)" class="o"/>'
    for s in (1, -1):
        g += f'<g transform="translate(600,276) scale({s},1)"><path d="M14 0C70 4 108 44 104 96L70 146L62 136L80 92C80 58 54 34 10 28z" fill="var(--steel)" class="o"/></g>'
    g += '<path d="M588 276h24v34l-12 16l-12 -16z" fill="var(--steel2)" class="o"/>'
    # control panel
    g += '<rect x="0" y="528" width="1200" height="102" fill="var(--pink2)"/><path d="M0 528H1200" stroke="var(--ink)" stroke-width="6"/>'
    g += '<text x="56" y="596" font-size="40" fill="var(--wh)">It does things, not just talk</text>'
    g += '<path d="M976 588V548" stroke="var(--ink)" stroke-width="12"/><circle cx="976" cy="546" r="22" fill="var(--yel)" class="o"/><ellipse cx="976" cy="596" rx="44" ry="14" fill="var(--ink)"/>'
    g += '<circle cx="1070" cy="582" r="26" fill="var(--cyan)" class="o"/><circle cx="1138" cy="582" r="26" fill="var(--grn)" class="o"/>'
    return page(fonts('family=Bungee'), css, canvas(g))


JOBS = {'redacted': redacted, 'matchbox': matchbox, 'container': container, 'safetycard': safetycard, 'keys': keys, 'clawmachine': clawmachine}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
