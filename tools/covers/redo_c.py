# Replacement covers for old posts, set C. Same rules as redo_a.py.
import math, random, sys
from covers import page, render, svg
from redo_a import fonts, canvas, icon, blob


# ---------------------------------------------------------------- 01 the @ sign is the hook
def hook():
    css = """
:root{--paper:#bcd9cf;--deep:#8fbdb1;--ink:#14302f;--red:#d63a2a;--yel:#f0b429;--cream:#fbf4e1;--blue:#1f5c7a}
text{font-family:"Gloock";fill:var(--ink)}
.q{font-family:"Work Sans";font-weight:600}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for i in range(5):
        y = 392 + i*54
        g += f'<path d="M0 {y}' + ''.join(f'q25 -18 50 0t50 0' for _ in range(13)) + f'V630H0z" fill="var(--deep)" opacity="{.28+i*.1}"/>'
    # line from the rod
    g += '<path d="M1200 18C1090 30 1010 20 936 66" fill="none" stroke="var(--ink)" stroke-width="4"/>'
    g += '<circle cx="934" cy="74" r="15" fill="none" stroke="var(--ink)" stroke-width="9"/>'
    # feather dressing behind the bowl
    for a, c in ((-58, 'var(--red)'), (-36, 'var(--yel)'), (-14, 'var(--red)'), (8, 'var(--cream)')):
        g += f'<path d="M1092 214C1150 190 1210 196 1260 232C1210 262 1150 262 1092 214z" transform="rotate({a} 1092 214)" fill="{c}" stroke="var(--ink)" stroke-width="5"/>'
    # @: outer ring open at lower right, inner a, tail runs on into a hook
    g += ('<g fill="none" stroke="var(--ink)" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M934 92C806 92 732 180 732 282C732 388 812 466 922 466" stroke-width="34"/>'
          '<path d="M934 92C1058 92 1126 172 1126 262C1126 338 1084 378 1042 378C1008 378 994 352 998 318L1008 214" stroke-width="34"/>'
          '<ellipse cx="924" cy="284" rx="74" ry="84" stroke-width="34"/>'
          '<path d="M922 466C1010 466 1040 500 1040 538C1040 584 1000 606 962 606C914 606 884 572 884 530" stroke-width="30"/>'
          '</g><path d="M884 496L846 552L884 540L906 556z" fill="var(--ink)" stroke="var(--ink)" stroke-width="8" stroke-linejoin="round"/>')
    g += '<circle cx="924" cy="284" r="26" fill="var(--red)"/><circle cx="924" cy="284" r="10" fill="var(--cream)"/>'
    g += icon('mailgrab', 64, 32, 98, '#000')
    g += '<text x="60" y="274" font-size="144" style="letter-spacing:-4px">MailGrab</text>'
    g += '<text x="64" y="342" font-size="52">The email scraper</text>'
    g += '<text x="64" y="402" font-size="52">that finds its own URLs</text>'
    g += '<text class="q" x="64" y="528" font-size="36">Concurrent crawling, robots.txt</text><text class="q" x="64" y="576" font-size="36">by default, MCP server</text>'
    return page(fonts('family=Gloock&family=Work+Sans:wght@600'), css, canvas(g))


# ---------------------------------------------------------------- 02 two embroidered merit patches
def patches():
    css = """
:root{--paper:#5b6236;--felt:#4d5430;--felt2:#6a7242;--cream:#f4ead0;--navy:#1f3350;--sea:#3f8ea6;--red:#c43d2b;--yel:#eab43a;--grey:#8fa0a8;--ink:#1b2230}
text{font-family:"Rokkitt";font-weight:800}
"""
    r = random.Random(2)
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for _ in range(2600):
        x, y, a = r.uniform(0, 1200), r.uniform(0, 630), r.uniform(0, 6.28)
        g += f'<path d="M{x:.0f} {y:.0f}l{9*math.cos(a):.1f} {9*math.sin(a):.1f}" stroke="{r.choice(["var(--felt)", "var(--felt2)"])}" stroke-width="1.6"/>'

    def patch(cx, cy, R, rim, ground, inner, top, pid):
        s = f'<circle cx="{cx+6}" cy="{cy+10}" r="{R+4}" fill="#3a4024"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="{rim}"/>'
        n = int(R*1.25)
        for i in range(n):
            a = math.pi*2*i/n
            s += f'<path d="M{cx+(R-19)*math.cos(a):.1f} {cy+(R-19)*math.sin(a):.1f}L{cx+(R+3)*math.cos(a+.018):.1f} {cy+(R+3)*math.sin(a+.018):.1f}" stroke="#00000033" stroke-width="2.4"/>'
        s += f'<circle cx="{cx}" cy="{cy}" r="{R-20}" fill="{ground}"/>'
        # horizontal satin stitches
        s += f'<g clip-path="url(#{pid})">' + ''.join(f'<path d="M{cx-R} {y}H{cx+R}" stroke="#ffffff17" stroke-width="2"/>' for y in range(cy-R, cy+R, 5))
        s += inner + '</g>'
        rr = R - 66
        s += f'<path id="t{pid}" d="M{cx-rr} {cy}a{rr} {rr} 0 0 1 {2*rr} 0" fill="none"/><text font-size="50" fill="var(--cream)" text-anchor="middle"><textPath href="#t{pid}" startOffset="50%">{top}</textPath></text>'
        return s, f'<clipPath id="{pid}"><circle cx="{cx}" cy="{cy}" r="{R-20}"/></clipPath>'
    st = 'stroke="var(--cream)" stroke-width="5" stroke-dasharray="11 6" fill="none"'
    # shark: back fin, body diving up out of the sea
    shark = ('<path d="M150 348C196 262 300 238 428 292C448 300 462 312 470 326C440 336 414 340 392 340L418 384C376 372 350 358 334 344C270 352 208 366 168 402C178 382 172 364 150 348z" fill="var(--grey)" stroke="var(--ink)" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M272 258C274 222 290 196 318 180C316 212 330 242 356 262z" fill="var(--grey)" stroke="var(--ink)" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M392 340C350 342 270 340 206 366C266 350 310 348 334 344z" fill="var(--cream)"/>'
             '<circle cx="416" cy="302" r="7" fill="var(--ink)"/><path d="M352 284q-8 18 2 34M336 282q-8 18 2 34M320 282q-8 18 2 34" stroke="var(--ink)" stroke-width="5" fill="none" stroke-linecap="round"/>'
             '<path d="M40 420q32 -30 64 0t64 0t64 0t64 0t64 0t64 0t64 0t64 0t64 0V640H40z" fill="var(--sea)"/>'
             f'<path d="M40 446q32 -30 64 0t64 0t64 0t64 0t64 0t64 0t64 0t64 0t64 0" {st}/><path d="M40 480q32 -30 64 0t64 0t64 0t64 0t64 0t64 0t64 0t64 0t64 0" {st}/>')
    a, d1 = patch(312, 318, 262, 'var(--yel)', 'var(--navy)', shark, 'PULL SHARK', 'pa')
    # pair: two git branches joined into one commit, held by two heads
    def head(cx, c, hair):
        return (f'<path d="M{cx-74} 470c0 -76 30 -104 74 -104s74 28 74 104z" fill="{c}" stroke="var(--ink)" stroke-width="6"/>'
                f'<circle cx="{cx}" cy="316" r="50" fill="#e3b48a" stroke="var(--ink)" stroke-width="6"/><path d="M{cx-50} 310c0 -68 100 -68 100 0c-30 4 -54 -6 -66 -20c-8 12 -20 18 -34 20z" fill="{hair}"/>')
    pair = head(808, 'var(--yel)', 'var(--ink)') + head(968, 'var(--cream)', '#7a3d1c')
    pair += '<path d="M600 452H1180V640H600z" fill="var(--navy)"/>'
    pair += '<path d="M808 478v14c0 18 80 10 80 34M968 478v14c0 18 -80 10 -80 34" fill="none" stroke="var(--yel)" stroke-width="9"/><circle cx="808" cy="476" r="14" fill="var(--cream)"/><circle cx="968" cy="476" r="14" fill="var(--cream)"/><circle cx="888" cy="530" r="14" fill="var(--cream)"/>'
    b, d2 = patch(888, 318, 262, 'var(--cream)', 'var(--red)', pair, 'PAIR EXTRAORDINAIRE', 'pb')
    b = b.replace('font-size="50"', 'font-size="43"')
    return page(fonts('family=Rokkitt:wght@800'), css, canvas(g + a + b, d1 + d2))


# ---------------------------------------------------------------- 08 fluorescent shelf card
def shelf():
    css = """
:root{--paper:#e9ecef;--card:#c8ee1e;--card2:#a7ca0c;--ink:#15170f;--red:#e0211b;--rail:#aab3ba;--rail2:#7f8a92;--w:#fff}
text{font-family:"Familjen Grotesk";font-weight:700;fill:var(--ink)}
.x{font-family:"Dela Gothic One";font-weight:400}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    # rows of identical cartons above the rail: the repeated prompt
    for i in range(11):
        g += f'<rect x="{-26+i*114}" y="-20" width="106" height="132" fill="#3d63d8"/><rect x="{-26+i*114}" y="46" width="106" height="36" fill="#fff"/><text x="{27+i*114}" y="73" font-size="25" text-anchor="middle" style="fill:#3d63d8">prompt</text>'
    g += '<rect y="112" width="1200" height="40" fill="var(--rail)"/><rect y="152" width="1200" height="12" fill="var(--rail2)"/>'
    g += '<g transform="rotate(-2 600 380)"><rect x="66" y="142" width="1084" height="462" rx="12" fill="var(--card2)"/><rect x="58" y="132" width="1084" height="462" rx="12" fill="var(--card)"/>'
    g += '<circle cx="110" cy="174" r="13" fill="var(--paper)"/><circle cx="1090" cy="174" r="13" fill="var(--paper)"/>'
    g += '<text x="150" y="212" font-size="52">Gemini prompt caching</text>'
    g += '<text class="x" x="96" y="446" font-size="226" textLength="560" lengthAdjust="spacingAndGlyphs" style="fill:var(--red)">95%</text>'
    g += '<text class="x" x="100" y="540" font-size="54">off cached input</text>'
    g += '<rect x="700" y="244" width="396" height="304" fill="var(--w)"/>'
    g += '<text x="724" y="292" font-size="34">gemini-4-neon</text>'
    g += '<text x="724" y="352" font-size="50">$3.00</text><path d="M718 336H856" stroke="var(--red)" stroke-width="8"/>'
    g += '<text class="x" x="720" y="456" font-size="102">$0.15</text><text x="724" y="494" font-size="28">per million tokens</text>'
    r = random.Random(5); x = 724
    while x < 1070:
        w = r.choice([3, 3, 5, 8]); g += f'<rect x="{x}" y="508" width="{w}" height="28" fill="var(--ink)"/>'; x += w + r.choice([3, 4, 6])
    g += '</g>'
    return page(fonts('family=Dela+Gothic+One&family=Familjen+Grotesk:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 09 guilloche note
def banknote():
    css = """
:root{--paper:#e8ebdd;--g1:#2f6b52;--g2:#7ba58c;--v:#6b4a86;--v2:#b39ac4;--ink:#1c2f27;--red:#b7282e}
text{fill:var(--ink)}
.e{font-family:"Playfair Display SC";font-weight:900}.f{font-family:"Playfair Display";font-weight:700}
"""
    def ros(cx, cy, R, r2, k, n, c, w=1.3, tw=0):
        s = ''
        for j in range(n):
            pts = []
            for i in range(0, 361, 2):
                t = math.radians(i)
                q = R + r2*math.sin(k*t + j*2*math.pi/n + tw)
                pts.append(f'{cx+q*math.cos(t):.1f} {cy+q*math.sin(t):.1f}')
            s += f'<path d="M{"L".join(pts)}z" fill="none" stroke="{c}" stroke-width="{w}"/>'
        return s
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for j in range(26):  # background wave field
        pts = [f'{x} {315+ (j-12.5)*22 + 26*math.sin(x/64 + j*.42) + 12*math.sin(x/23 - j*.3):.1f}' for x in range(0, 1201, 6)]
        g += f'<path d="M{"L".join(pts)}" fill="none" stroke="{"var(--g2)" if j%2 else "var(--v2)"}" stroke-width="1.2" opacity=".75"/>'
    # border lattice
    for j in range(8):
        for y0 in (36, 594):
            pts = [f'{x} {y0 + 17*math.sin(x/19 + j*math.pi/4):.1f}' for x in range(22, 1179, 3)]
            g += f'<path d="M{"L".join(pts)}" fill="none" stroke="var(--g1)" stroke-width="1.5"/>'
        for x0 in (36, 1164):
            pts = [f'{x0 + 17*math.sin(y/19 + j*math.pi/4):.1f} {y}' for y in range(22, 609, 3)]
            g += f'<path d="M{"L".join(pts)}" fill="none" stroke="var(--g1)" stroke-width="1.5"/>'
    # main rosette
    g += '<circle cx="312" cy="315" r="212" fill="var(--paper)"/>'
    g += ros(312, 315, 178, 32, 12, 8, 'var(--g1)', 1.8) + ros(312, 315, 132, 26, 16, 8, 'var(--v)', 1.6) + ros(312, 315, 92, 20, 9, 6, 'var(--g1)', 1.6)
    g += '<circle cx="312" cy="315" r="96" fill="var(--paper)"/><text class="e" x="312" y="337" font-size="62" text-anchor="middle">$75M</text>'
    # cartouche
    g += '<rect x="560" y="112" width="556" height="286" fill="var(--paper)" stroke="var(--g1)" stroke-width="5"/><rect x="572" y="124" width="532" height="262" fill="none" stroke="var(--g1)" stroke-width="2"/>'
    g += '<text class="e" x="838" y="232" font-size="104" text-anchor="middle">Manus AI</text>'
    g += '<text class="f" x="838" y="300" font-size="42" text-anchor="middle">Benchmark led the round</text><text class="f" x="838" y="352" font-size="42" text-anchor="middle">into a Chinese startup</text>'
    g += '<g transform="rotate(-6 838 478)"><rect x="560" y="428" width="560" height="104" fill="var(--paper)" stroke="var(--red)" stroke-width="9"/><text class="f" x="840" y="497" font-size="47" text-anchor="middle" style="fill:var(--red);font-weight:900">US Treasury review</text></g>'
    return page(fonts('family=Playfair+Display+SC:wght@900&family=Playfair+Display:wght@700;900'), css, canvas(g))


# ---------------------------------------------------------------- 20 the repo as one worn paperback
def paperback():
    css = """
:root{--paper:#d9c7dd;--cov:#6d2462;--cov2:#541a4b;--cream:#f5ecd8;--pg:#e6d9bd;--pg2:#cdbd9b;--ink:#241321;--sh:#b7a0bd}
text{font-family:"Josefin Sans";font-weight:700;fill:var(--cream)}
.g{font-family:"Gelasio";font-weight:700}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<g transform="rotate(-3 600 315)">'
    g += '<path d="M70 44H1170V640H70z" fill="var(--sh)" transform="translate(22,26)"/>'
    g += '<path d="M1096 40H1152V614H1096z" fill="var(--pg)"/>' + ''.join(f'<path d="M{1100+i*6} 42V612" stroke="var(--pg2)" stroke-width="1.6"/>' for i in range(9))
    g += '<path d="M48 28H1108V606H48z" fill="var(--cov)"/><path d="M48 28H116V606H48z" fill="var(--cov2)"/>'
    g += '<rect x="116" y="196" width="992" height="256" fill="var(--cream)"/><rect x="48" y="196" width="68" height="256" fill="#e3d7be"/>'
    g += '<path d="M116 28V606" stroke="var(--ink)" stroke-width="2" opacity=".5"/><path d="M130 28V606" stroke="#fff" stroke-width="2" opacity=".25"/>'
    # creases
    g += '<path d="M1108 560L1062 606M1108 520L1022 606" stroke="var(--cream)" stroke-width="2.5" opacity=".7"/><path d="M1108 566V606H1066z" fill="var(--pg)"/>'
    g += '<ellipse cx="612" cy="112" rx="196" ry="52" fill="var(--cream)"/><text x="612" y="126" font-size="40" text-anchor="middle" style="fill:var(--cov)">One text file</text>'
    g += '<text class="g" x="612" y="348" font-size="152" text-anchor="middle" style="fill:var(--ink);letter-spacing:-4px">Gitingest</text>'
    g += '<text x="612" y="416" font-size="39" text-anchor="middle" style="fill:var(--ink)">A whole GitHub repo your LLM can read</text>'
    g += icon('github', 572, 478, 80, 'var(--cream)')
    g += '<text x="166" y="534" font-size="36">Summary, file tree</text><text x="1060" y="534" font-size="36" text-anchor="end">Token count</text>'
    g += '<text transform="translate(96,324) rotate(90)" font-size="44" text-anchor="middle" class="g" style="fill:var(--ink)">Gitingest</text></g>'
    return page(fonts('family=Josefin+Sans:wght@700&family=Gelasio:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 25 sorting-office pigeonholes; stacks are to scale with stars
def pigeonholes():
    css = """
:root{--paper:#b9834a;--w2:#9c6b38;--w3:#d19c60;--hole:#3b2412;--hole2:#2a180b;--cream:#fbf1dc;--ink:#2b1a0d;--brass:#e3b84c}
text{font-family:"Zilla Slab";font-weight:700;fill:var(--ink)}
"""
    T = [('listmonk', 24553), ('BillionMail', 16521), ('Mautic', 11162), ('Keila', 2275), ('phpList', 883)]
    r = random.Random(9)
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for i in range(26):
        y = 8 + i*25; g += f'<path d="M0 {y}C300 {y+r.uniform(-9,9):.0f} 800 {y+r.uniform(-9,9):.0f} 1200 {y+r.uniform(-5,5):.0f}" stroke="var(--w2)" stroke-width="{r.uniform(1,3):.1f}" fill="none" opacity=".5"/>'
    g += '<rect x="36" y="30" width="1128" height="126" fill="var(--cream)" stroke="var(--ink)" stroke-width="5"/>'
    g += '<text x="600" y="118" font-size="72" text-anchor="middle">Open-source bulk email senders</text>'
    cols = ['#fbf1dc', '#f2dfba', '#cfe0ea', '#f7e9cf', '#e9c9b8']
    for k, (n, s) in enumerate(T):
        x = 36 + k*228; w = 216
        g += f'<rect x="{x}" y="182" width="{w}" height="330" fill="var(--hole)"/><path d="M{x} 182h{w}v26H{x+18}V512H{x}z" fill="var(--hole2)"/>'
        m = round(s/1000)
        for j in range(m):
            y = 500 - j*12
            dx = r.uniform(-7, 7)
            g += f'<rect x="{x+26+dx:.1f}" y="{y-1:.1f}" width="166" height="11" rx="2" fill="{cols[r.randrange(5)]}" stroke="var(--ink)" stroke-width="1.4" transform="rotate({r.uniform(-.7,.7):.2f} {x+108} {y})"/>'
        g += f'<rect x="{x}" y="512" width="{w}" height="96" fill="var(--w3)"/><rect x="{x+10}" y="522" width="{w-20}" height="76" rx="6" fill="var(--brass)"/><rect x="{x+16}" y="528" width="{w-32}" height="64" fill="var(--cream)"/>'
        g += f'<text x="{x+w/2}" y="557" font-size="33" text-anchor="middle">{n}</text><text x="{x+w/2}" y="585" font-size="26" text-anchor="middle" style="font-weight:500">{s:,} stars</text>'
    return page(fonts('family=Zilla+Slab:wght@500;700'), css, canvas(g))


# ---------------------------------------------------------------- 29 the smallest specimen in the drawer
def specimen():
    css = """
:root{--paper:#2d2a26;--felt:#f3efe4;--ink:#25221e;--red:#c33a22;--lab:#fffdf6;--line:#cfc7b4;--wood:#57402c;--wood2:#3f2d1e}
text{fill:var(--ink)}
.b{font-family:"Bodoni Moda";font-weight:700}.h{font-family:"Reenie Beanie"}.i{font-family:"Bodoni Moda";font-style:italic;font-weight:500}
"""
    g = '<rect width="1200" height="630" fill="var(--wood)"/><path d="M0 0L38 38H1162L1200 0zM0 630L38 592H1162L1200 630z" fill="var(--wood2)"/>'
    g += '<rect x="38" y="38" width="1124" height="554" fill="#d9d2c0"/><rect x="52" y="54" width="1110" height="538" fill="var(--felt)"/>'
    # crab, deliberately tiny
    crab = ('<g stroke="#5e1509" stroke-width="3" stroke-linecap="round" fill="none"><path d="M-26 4l-22 -8l-12 14M-26 10l-24 4l-8 16M-22 18l-18 12l-2 14M26 4l22 -8l12 14M26 10l24 4l8 16M22 18l18 12l2 14"/><path d="M-22 -8C-40 -18 -46 -30 -40 -42M22 -8C40 -18 46 -30 40 -42" stroke-width="5"/></g>'
            '<path d="M-46 -36c-10 -18 6 -34 18 -30c-8 8 -6 14 2 18c-2 12 -12 18 -20 12zM46 -36c10 -18 -6 -34 -18 -30c8 8 6 14 -2 18c2 12 12 18 20 12z" fill="var(--red)" stroke="#5e1509" stroke-width="3" stroke-linejoin="round"/>'
            '<ellipse cx="0" cy="6" rx="33" ry="22" fill="var(--red)" stroke="#5e1509" stroke-width="3"/><path d="M-9 -16v-9M9 -16v-9" stroke="#5e1509" stroke-width="3"/><circle cx="-9" cy="-27" r="4" fill="#25221e"/><circle cx="9" cy="-27" r="4" fill="#25221e"/><path d="M-18 8q18 12 36 0" stroke="#5e1509" stroke-width="2.5" fill="none"/>')
    g += f'<g transform="translate(920,216) scale(1.12)"><ellipse cx="6" cy="34" rx="44" ry="9" fill="#ddd5c2"/>{crab}<path d="M2 6L16 -70" stroke="#8d8d8d" stroke-width="3.5"/><circle cx="17" cy="-74" r="8" fill="#2f5fa8"/></g>'
    # scale bar
    g += '<path d="M820 320H1020M820 308v24M1020 308v24" stroke="var(--ink)" stroke-width="4"/><text x="920" y="362" font-size="32" text-anchor="middle" class="i">under 10MB of RAM</text>'
    # label
    g += '<g transform="translate(26,0) rotate(-1.6 884 474)"><rect x="694" y="412" width="384" height="126" fill="#dcd4c0"/><rect x="688" y="405" width="384" height="126" fill="var(--lab)" stroke="var(--ink)" stroke-width="2"/><path d="M706 462H1054M706 512H1054" stroke="var(--line)" stroke-width="2"/><text class="h" x="716" y="456" font-size="43">found on a $10 board</text><text class="h" x="716" y="507" font-size="43">boots in under 1 second</text></g>'
    g += '<text class="b" x="100" y="284" font-size="132" style="letter-spacing:-5px">PicoClaw</text>'
    g += '<text class="i" x="106" y="352" font-size="41">An AI agent in Go, small enough</text><text class="i" x="106" y="406" font-size="41">for the cheapest hardware</text>'
    return page(fonts('family=Bodoni+Moda:ital,opsz,wght@0,6..96,700;1,6..96,500&family=Reenie+Beanie'), css, canvas(g))


# ---------------------------------------------------------------- 30 enamel danger sign
def danger():
    css = """
:root{--paper:#9aa3a2;--w:#f7f5ee;--k:#16161a;--red:#cf1f25;--sh:#7b8584}
text{font-family:"Archivo Narrow";font-weight:700;fill:var(--k)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for x in range(0, 1200, 100):
        g += f'<path d="M{x} 0V630" stroke="var(--sh)" stroke-width="5"/><path d="M{x+50} 0V630" stroke="#b3bbba" stroke-width="14"/>'
    g += '<rect x="64" y="42" width="1088" height="560" rx="30" fill="var(--sh)"/><rect x="54" y="30" width="1092" height="562" rx="30" fill="var(--w)"/><rect x="70" y="46" width="1060" height="530" rx="20" fill="none" stroke="var(--k)" stroke-width="6"/>'
    g += '<path d="M90 46H1110a20 20 0 0 1 20 20V216H70V66a20 20 0 0 1 20 -20z" fill="var(--k)"/><ellipse cx="600" cy="131" rx="420" ry="72" fill="var(--red)" stroke="var(--w)" stroke-width="7"/><text x="600" y="172" font-size="122" text-anchor="middle" style="fill:var(--w);letter-spacing:4px">DANGER</text>'
    for x, y in ((96, 72), (1104, 72), (96, 550), (1104, 550)):
        g += f'<circle cx="{x}" cy="{y}" r="11" fill="#c5cac8" stroke="var(--k)" stroke-width="3"/><path d="M{x-6} {y-6}l12 12" stroke="var(--k)" stroke-width="3"/>'
    # pictogram: claw closing on a key held by a hand
    g += '<g transform="translate(112,236)"><path d="M140 12L286 280H-6z" fill="var(--w)" stroke="var(--k)" stroke-width="0"/>'
    g += '<path d="M0 72C0 24 62 -2 134 10C196 20 244 52 262 100C222 92 190 98 172 118C150 138 146 160 150 184C164 168 190 158 220 160C244 162 262 172 272 188C246 246 178 282 104 268C38 256 0 206 0 150z" fill="var(--k)"/>'
    g += '<g transform="translate(176,112)"><circle cx="150" cy="28" r="30" fill="none" stroke="var(--red)" stroke-width="17"/><path d="M120 28H4M22 28v26M50 28v20" stroke="var(--red)" stroke-width="17" fill="none"/></g></g>'
    g += '<text x="494" y="322" font-size="82">OpenClaw holds</text><text x="494" y="404" font-size="82">your keys</text>'
    g += '<text x="496" y="470" font-size="40" style="font-weight:600">Broad permissions. Prompt injection.</text><text x="496" y="520" font-size="40" style="font-weight:600">Malicious skills. Lock it down first.</text>'
    return page(fonts('family=Archivo+Narrow:wght@600;700'), css, canvas(g))


JOBS = {'hook': hook, 'patches': patches, 'shelf': shelf, 'banknote': banknote, 'paperback': paperback, 'pigeonholes': pigeonholes, 'specimen': specimen, 'danger': danger}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
