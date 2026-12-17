# Replacement covers for old posts, set E. Same rules as redo_a.py.
import math, random, sys
from covers import page, render, svg
from redo_a import fonts, canvas, icon, blob


# ---------------------------------------------------------------- 46 diner letterboard
def letterboard():
    css = """
:root{--paper:#c79a5e;--felt:#17181b;--gr:#0b0c0e;--w:#f7f6f1;--oak:#c79a5e;--oak2:#a67c44;--y:#ffd23f}
text{font-family:"Oswald";font-weight:500;fill:var(--w)}
"""
    r = random.Random(12)
    g = '<rect width="1200" height="630" fill="var(--oak)"/><path d="M0 0L34 34H1166L1200 0zM0 630L34 596H1166L1200 630z" fill="var(--oak2)"/><rect x="34" y="34" width="1132" height="562" fill="var(--felt)"/>'
    for y in range(40, 596, 11):
        g += f'<path d="M34 {y}H1166" stroke="var(--gr)" stroke-width="4"/>'
    W = {'I': .30, ' ': .32, '.': .26, ',': .26, 'M': .68, 'W': .74, '1': .42, '?': .5, '$': .56, '+': .5, 'L': .43, 'E': .45, 'F': .44, 'J': .3, 'T': .46}

    def line(txt, x, y, size, sp, fill='var(--w)', end=False):
        adv = [(W.get(c, .57)*size + sp) for c in txt]
        if end: x -= sum(adv)
        s = ''
        for c, a in zip(txt, adv):
            if c != ' ':
                cx = x + a/2
                s += f'<text x="{cx:.1f}" y="{y + r.uniform(-2, 2):.1f}" font-size="{size}" text-anchor="middle" transform="rotate({r.uniform(-2.2, 2.2):.2f} {cx:.1f} {y-size/3:.0f})" style="fill:{fill}">{c}</text>'
            x += a
        return s
    g += line('WHICH AGENT IS', 84, 146, 80, 7) + line('WORTH PAYING FOR?', 84, 250, 80, 7)
    for i, (a, b) in enumerate((('COPILOT BUSINESS', '$19'), ('CLAUDE CODE, PRO', '$20'), ('OPENCODE, FREE MODELS', '$0'))):
        g += line(a, 84, 374 + i*86, 56, 5) + line(b, 1116, 374 + i*86, 64, 5, 'var(--y)', True)
    return page(fonts('family=Oswald:wght@500'), css, canvas(g))


# ---------------------------------------------------------------- 47 flat-pack assembly leaflet
def flatpack():
    css = """
:root{--paper:#fdfdfb;--ink:#111;--t:#ece9e2;--sh:#d9d5cb}
text{font-family:"Instrument Sans";font-weight:700;fill:var(--ink)}
.o{stroke:var(--ink);stroke-width:5;stroke-linejoin:round;stroke-linecap:round;fill:#fff}
.l{stroke:var(--ink);stroke-width:5;stroke-linecap:round;stroke-linejoin:round;fill:none}
"""
    def box(x, y, w, h, d):
        return (f'<path class="o" d="M{x} {y}h{w}v{h}h{-w}z"/><path class="o" d="M{x} {y}l{d} {-d*.6}h{w}l{-d} {d*.6}z" style="fill:var(--t)"/>'
                f'<path class="o" d="M{x+w} {y}l{d} {-d*.6}v{h}l{-d} {d*.6}z" style="fill:var(--sh)"/>')

    def sheet(x, y):
        return (f'<path class="o" d="M{x} {y}h84l30 30v126H{x}z"/><path class="o" d="M{x+84} {y}v30h30z" style="fill:var(--sh)"/>'
                + ''.join(f'<path class="l" d="M{x+18} {y+54+i*23}h{[76, 60, 80, 44][i]}"/>' for i in range(4)))

    def server(x, y):
        return box(x, y, 140, 104, 38) + ''.join(f'<path class="l" d="M{x+18} {y+25+i*27}h76"/><circle cx="{x+120}" cy="{y+25+i*27}" r="5" fill="var(--ink)"/>' for i in range(3))

    def term(x, y):
        return (f'<rect class="o" x="{x}" y="{y}" width="164" height="104" rx="10"/><path d="M{x+26} {y+30}l20 19l-20 19M{x+60} {y+72}h38" fill="none" stroke="var(--ink)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<path class="o" d="M{x-18} {y+104}h200l12 20H{x-30}z" style="fill:var(--t)"/>')
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<text x="50" y="112" font-size="86" style="letter-spacing:-3px">How I run this blog</text>'
    g += '<rect x="52" y="160" width="520" height="418" rx="18" fill="none" stroke="var(--ink)" stroke-width="5"/>'
    for y, art, t in ((176, '<g transform="translate(126,184) scale(.82)">' + sheet(0, 0) + '</g>', 'CLAUDE.md'), (330, '<g transform="translate(96,352) scale(.82)">' + server(0, 18) + '</g>', 'blog-mcp'), (456, '<g transform="translate(106,466) scale(.78)">' + term(0, 0) + '</g>', 'Claude Code')):
        yy = {176: 280, 330: 426, 456: 530}[y]
        g += art + f'<text x="266" y="{yy}" font-size="44">1x</text><text x="330" y="{yy}" font-size="36" style="font-weight:500">{t}</text>'
    # step one: file and server drop into the terminal box
    g += '<text x="612" y="250" font-size="110">1</text>'
    ax = 724
    g += box(ax, 444, 350, 84, 56)
    g += f'<path class="o" d="M{ax+50} 428h104l20 -12h-104zM{ax+196} 428h130l20 -12h-130z" style="fill:var(--ink)"/>'
    g += sheet(ax+52, 180) + server(ax+196, 226)
    for x in (ax+110, ax+268):
        g += f'<path class="l" d="M{x} 350v40" stroke-dasharray="1 12"/><path class="l" d="M{x-13} 386l13 16l13 -16"/>'
    g += f'<text x="{ax+175}" y="502" font-size="44" text-anchor="middle">Claude Code</text>'
    g += f'<path class="l" d="M{ax+6} 570h52m-15 -14l15 14l-15 14"/><text x="{ax+78}" y="582" font-size="36" style="font-weight:500">one Jekyll post</text>'
    return page(fonts('family=Instrument+Sans:wght@500;700'), css, canvas(g))


# ---------------------------------------------------------------- 49 tear-off calendar leaf
def calendar():
    css = """
:root{--paper:#0f5f46;--leaf:#fdf3e7;--red:#cf2318;--grn:#0f7a52;--ink:#1b1a18;--moon:#f6d98a;--dk:#0a4835}
text{font-family:"Noto Serif SC";font-weight:900;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<circle cx="980" cy="150" r="250" fill="var(--dk)"/><circle cx="980" cy="150" r="112" fill="var(--moon)"/><circle cx="1030" cy="124" r="98" fill="var(--dk)"/>'
    for i in range(6, 0, -1):
        g += f'<rect x="{62+i*3}" y="{54+i*4}" width="430" height="540" fill="{"#e9dcc8" if i%2 else "#f6ead8"}"/>'
    g += '<path d="M62 54H492V594H100L62 560z" fill="var(--leaf)"/><path d="M62 560L100 594V560z" fill="#e0cfb5"/>'
    g += '<rect x="50" y="26" width="454" height="58" fill="var(--red)"/><circle cx="160" cy="55" r="9" fill="var(--dk)"/><circle cx="394" cy="55" r="9" fill="var(--dk)"/>'
    g += '<text x="92" y="146" font-size="38" style="fill:var(--red)">2026</text><text x="462" y="146" font-size="38" text-anchor="end" style="fill:var(--red)">July</text>'
    g += '<text x="270" y="408" font-size="292" text-anchor="middle" style="fill:var(--red);letter-spacing:-14px">16</text>'
    g += '<path d="M92 446H462" stroke="var(--red)" stroke-width="4"/><text x="277" y="506" font-size="46" text-anchor="middle" style="fill:var(--grn)">七月 星期四</text><text x="277" y="560" font-size="32" text-anchor="middle">Kimi K3 is released</text>'
    g += '<text x="556" y="404" font-size="150" style="fill:var(--leaf);letter-spacing:-5px">Kimi K3</text>'
    g += '<text x="562" y="474" font-size="35" style="fill:var(--moon);font-weight:600">Moonshot\'s agent: cheap, not free</text><text x="562" y="530" font-size="35" style="fill:var(--moon);font-weight:600">$3 in, $15 out per million tokens</text>'
    return page(fonts('family=Noto+Serif+SC:wght@600;900'), css, canvas(g))


# ---------------------------------------------------------------- 50 two name badges, one name
def badges():
    css = """
:root{--paper:#b9b4a9;--k1:#a9a498;--k2:#c8c3b8;--red:#d62828;--blue:#1769c2;--w:#fffefb;--ink:#14141c;--sh:#8f8a7e}
text{font-family:"Nunito Sans";font-weight:900;fill:var(--w)}
.p{font-family:"Permanent Marker";font-weight:400}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for x in range(0, 1200, 24):
        for y in range(-10, 640, 20):
            g += f'<path d="M{x} {y}l12 14l12 -14" fill="none" stroke="{"var(--k1)" if (x//24)%2 else "var(--k2)"}" stroke-width="6"/>'

    def badge(x, y, rot, c, who, size, ty, tilt):
        return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-262" y="-186" width="540" height="392" rx="34" fill="var(--sh)"/><rect x="-270" y="-196" width="540" height="392" rx="34" fill="{c}"/>'
                f'<text x="0" y="-116" font-size="70" text-anchor="middle" style="letter-spacing:5px">HELLO</text><text x="0" y="-72" font-size="34" text-anchor="middle" style="font-weight:800">my name is</text>'
                f'<rect x="-252" y="-50" width="504" height="182" fill="var(--w)"/><text class="p" x="0" y="{ty}" font-size="{size}" text-anchor="middle" style="fill:var(--ink)" transform="rotate({tilt})">Cowork</text>'
                f'<text x="0" y="176" font-size="36" text-anchor="middle" style="font-weight:800">{who}</text></g>')
    g += badge(318, 336, -5, 'var(--blue)', 'from Microsoft Copilot', 112, 80, -2)
    g += badge(878, 300, 4, 'var(--red)', 'from Claude', 114, 82, 3)
    return page(fonts('family=Nunito+Sans:wght@800;900&family=Permanent+Marker'), css, canvas(g))


# ---------------------------------------------------------------- 51 five switches, one worth turning on
def switches():
    css = """
:root{--paper:#f3df8e;--pl:#fffdf4;--pl2:#d8c36c;--ink:#262216;--off:#efe9d8;--off2:#cfc7b0;--on:#e8467c;--on2:#b32f5c}
text{font-family:"Red Hat Display";font-weight:800;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<text x="62" y="108" font-size="66" style="letter-spacing:-1px">n8n\'s August agent update:</text><text x="62" y="184" font-size="66" style="letter-spacing:-1px">which one to turn on</text>'
    g += '<rect x="72" y="240" width="1076" height="252" rx="22" fill="var(--pl2)"/><rect x="62" y="228" width="1076" height="252" rx="22" fill="var(--pl)" stroke="var(--ink)" stroke-width="5"/>'
    names = [('Tool data', 'in editor'), ('JSON from', 'an example'), ('HTTP error', 'bodies'), ('Human', 'approval'), ('Tool', 'order')]
    for i, (a, b) in enumerate(names):
        x = 168 + i*216
        on = i == 3
        g += f'<rect x="{x-58}" y="258" width="116" height="192" rx="12" fill="var(--ink)"/>'
        if on:
            g += f'<path d="M{x-50} 266h100v98h-100z" fill="var(--on)"/><path d="M{x-50} 364h100v78h-100z" fill="var(--on2)"/><path d="M{x} 294v40" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
        else:
            g += f'<path d="M{x-50} 266h100v78h-100z" fill="var(--off2)"/><path d="M{x-50} 344h100v98h-100z" fill="var(--off)"/><circle cx="{x}" cy="394" r="15" fill="none" stroke="var(--ink)" stroke-width="7"/>'
        for sy in (243, 465):
            g += f'<circle cx="{x}" cy="{sy}" r="6" fill="var(--off2)" stroke="var(--ink)" stroke-width="2.5"/>'
        f = 'style="fill:var(--on2)"' if on else 'style="font-weight:600"'
        g += f'<text x="{x}" y="540" font-size="35" text-anchor="middle" {f}>{a}</text><text x="{x}" y="582" font-size="35" text-anchor="middle" {f}>{b}</text>'
    return page(fonts('family=Red+Hat+Display:wght@600;800'), css, canvas(g))


JOBS = {'letterboard': letterboard, 'flatpack': flatpack, 'calendar': calendar, 'badges': badges, 'switches': switches}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
