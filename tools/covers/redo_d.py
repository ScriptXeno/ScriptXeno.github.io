# Replacement covers for old posts, set D. Same rules as redo_a.py.
import math, random, sys
from covers import page, render, svg
from redo_a import fonts, canvas, icon, blob


# ---------------------------------------------------------------- 31 shadow board: unmaintained tools are only outlines
def pegboard():
    css = """
:root{--paper:#e7ded0;--hole:#b5a78f;--ink:#23262b;--out:#c5503a;--steel:#b9c3c8;--steel2:#7d8a91;--h1:#1f7a6d;--h2:#e0a21b;--h3:#2b4c9b;--tag:#fff}
text{font-family:"Bricolage Grotesque";font-weight:800;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for x in range(18, 1200, 34):
        for y in range(18, 630, 34):
            g += f'<circle cx="{x}" cy="{y}" r="4.4" fill="var(--hole)"/>'
    g += '<rect x="52" y="44" width="1096" height="154" fill="var(--ink)"/><text x="84" y="116" font-size="66" style="fill:var(--paper)">7 email scrapers on GitHub</text><text x="84" y="172" font-size="40" style="fill:#f0b7a8;font-weight:600">Compared. Only 3 are still maintained.</text>'
    T = [('theHarvester', 1, 'h1'), ('EmailHarvester', 1, 'h3'), ('MailGrab', 1, 'h2'), ('GHunt', 0, ''), ('Email Scraper Tool', 0, ''), ('Email-Scraping', 0, ''), ('Email-Harvester', 0, '')]
    W = [(62, 1), (48, 1), (76, 1), (58, 0), (44, 0), (70, 0), (52, 0)]
    for k, ((n, live, c), (hw, _)) in enumerate(zip(T, W)):
        x = 132 + k*156
        blade = f'M{x-15} 372L{x-hw} 498H{x+hw}L{x+15} 372z'
        handle = f'M{x-17} 250a17 17 0 0 1 34 0l7 112a8 8 0 0 1 -8 9h-32a8 8 0 0 1 -8 -9z'
        if live:
            g += f'<g transform="translate(7,9)" fill="var(--hole)"><path d="{blade}"/><path d="{handle}"/></g>'
            g += f'<path d="{blade}" fill="var(--steel)" stroke="var(--ink)" stroke-width="4" stroke-linejoin="round"/><path d="M{x-hw+4} 488H{x+hw-4}" stroke="var(--steel2)" stroke-width="10"/><path d="{handle}" fill="var(--{c})" stroke="var(--ink)" stroke-width="4"/><circle cx="{x}" cy="256" r="7" fill="var(--ink)"/>'
        else:
            g += f'<g fill="none" stroke="var(--out)" stroke-width="5" stroke-linejoin="round"><path d="{blade}"/><path d="{handle}"/></g>'
        g += f'<path d="M{x} 258v-16" stroke="var(--steel2)" stroke-width="8" stroke-linecap="round"/>'
        words = n.split(' ') if ' ' in n else ([n] if len(n) < 10 else {'theHarvester': ['the', 'Harvester'], 'EmailHarvester': ['Email', 'Harvester'], 'Email-Scraping': ['Email-', 'Scraping'], 'Email-Harvester': ['Email-', 'Harvester']}[n])
        if len(words) == 3: words = ['Email', 'Scraper Tool']
        for j, w in enumerate(words):
            g += f'<text x="{x}" y="{544 + j*29}" font-size="{22 if len(w)>10 else 25}" text-anchor="middle">{w}</text>'
    return page(fonts('family=Bricolage+Grotesque:wght@600;800'), css, canvas(g))


# ---------------------------------------------------------------- 32 jukebox title strips
def jukebox():
    css = """
:root{--paper:#16202c;--strip:#fff8e6;--red:#d8303a;--blue:#2a8fb5;--ink:#1a1a1a;--chr:#cfd6da;--chr2:#8c979e;--yel:#ffcf4a}
text{fill:var(--ink)}
.t{font-family:"Special Gothic Expanded One","Archivo";font-weight:700}.y{font-family:"Courier Prime";font-weight:700}.h{font-family:"Kaushan Script"}
"""
    R = [("OpenClaw", "395,840"), ("Matt Pocock's skills", "342,340"), ("Superpowers", "334,643"), ("DeepSeek Harness", "292,135"), ("OpenCode", "231,721"),
         ("Ponytail", "206,854"), ("Anthropic's skills", "205,661"), ("Orca", "164,671"), ("HyperFrames", "97,262"), ("Understand Anything", "95,850"),
         ("T3 Code", "92,797"), ("AI Engineering", "82,102"), ("CodeGraph", "79,805"), ("DevTools MCP", "61,909"), ("Agent Memory", "30,813")]
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<path d="M0 0H1200V134H0z" fill="var(--red)"/><path d="M0 134H1200" stroke="var(--chr)" stroke-width="10"/><path d="M0 144H1200" stroke="var(--chr2)" stroke-width="5"/>'
    g += '<text class="h" x="600" y="96" font-size="80" text-anchor="middle" style="fill:var(--strip)">Trending GitHub repos, 2026</text>'
    for k, (n, s) in enumerate(R):
        c, r = divmod(k, 5)
        x, y = 34 + c*382, 166 + r*90
        col = 'var(--red)' if (c + r) % 2 == 0 else 'var(--blue)'
        g += f'<rect x="{x+58}" y="{y}" width="310" height="80" rx="3" fill="var(--strip)"/>'
        g += f'<path d="M{x+58} {y+27}H{x+78}L{x+92} {y+40}L{x+78} {y+53}H{x+58}zM{x+368} {y+27}H{x+348}L{x+334} {y+40}L{x+348} {y+53}H{x+368}z" fill="{col}"/><path d="M{x+92} {y+40}H{x+334}" stroke="{col}" stroke-width="3"/>'
        g += f'<text class="y" x="{x+213}" y="{y+29}" font-size="{25 if len(n)<17 else 21}" text-anchor="middle">{n}</text><text class="y" x="{x+213}" y="{y+67}" font-size="24" text-anchor="middle" style="fill:#5b5348">{s} stars</text>'
        g += f'<rect x="{x}" y="{y+8}" width="48" height="64" rx="9" fill="var(--chr)"/><rect x="{x+5}" y="{y+13}" width="38" height="54" rx="6" fill="var(--yel)"/><text class="y" x="{x+24}" y="{y+49}" font-size="27" text-anchor="middle">{"ABC"[c]}{r+1}</text>'
    return page(fonts('family=Courier+Prime:wght@700&family=Kaushan+Script'), css, canvas(g))


# ---------------------------------------------------------------- 33 seventies stripes
def groovy():
    css = """
:root{--paper:#f7e6c4;--a:#5b2a1a;--b:#b8421f;--c:#e87722;--d:#f2ae2e;--e:#2f7f79}
text{font-family:"Shrikhand";fill:var(--a)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    cols = ['a', 'b', 'c', 'd', 'e']
    for i, c in enumerate(cols):
        o = i*36
        g += f'<path d="M-20 {600-o}H{640+0}A{330-o} {330-o} 0 0 0 {970-o} {270}V-20" fill="none" stroke="var(--{c})" stroke-width="36"/>' if False else ''
    # stripes run along the floor, loop once around a sun and leave at the top right
    for i, c in enumerate(cols):
        r = 238 - i*36
        g += f'<path d="M-20 {318+r}H900A{r} {r} 0 1 0 {900-r} 318V{318}" fill="none" stroke="var(--{c})" stroke-width="36.6"/>'
    for i, c in enumerate(cols):
        r = 238 - i*36
        g += f'<path d="M{900-r} 318A{r} {r} 0 0 1 900 {318-r}H1220" fill="none" stroke="var(--{c})" stroke-width="36.6"/>'
    g += '<circle cx="900" cy="318" r="62" fill="var(--c)"/>'
    g += '<text x="56" y="172" font-size="142">Vibe</text><text x="56" y="306" font-size="142">Coding</text>'
    g += '<text x="62" y="374" font-size="35" style="fill:var(--b)">Custom apps, up to 70% less</text>'
    return page(fonts('family=Shrikhand'), css, canvas(g))


# ---------------------------------------------------------------- 36 Bauhaus tiles: the bubble becomes a worker
def bauhaus():
    css = """
:root{--paper:#efe9dc;--r:#d83a26;--y:#f2bd1d;--b:#1f4fa0;--k:#161616}
text{font-family:"Lexend";font-weight:800;fill:var(--k)}
"""
    q = 210
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    def t(c, r, bg, inner): return f'<g transform="translate({570+c*q},{r*q})"><rect width="{q}" height="{q}" fill="{bg}"/>{inner}</g>'
    P, R, Y, B, K = 'var(--paper)', 'var(--r)', 'var(--y)', 'var(--b)', 'var(--k)'
    g += t(0, 0, Y, f'<circle cx="105" cy="105" r="78" fill="{K}"/><path d="M27 105V183H105z" fill="{K}"/><circle cx="72" cy="105" r="11" fill="{Y}"/><circle cx="105" cy="105" r="11" fill="{Y}"/><circle cx="138" cy="105" r="11" fill="{Y}"/>')
    g += t(1, 0, R, f'<path d="M0 0A210 210 0 0 1 210 210H0z" fill="{P}"/><path d="M0 70A140 140 0 0 1 140 210H0z" fill="{R}"/><path d="M0 140A70 70 0 0 1 70 210H0z" fill="{P}"/>')
    g += t(2, 0, B, f'<path d="M0 105H105V0A105 105 0 0 1 105 210V105" fill="{P}"/><circle cx="52" cy="158" r="36" fill="{Y}"/>')
    g += t(0, 1, P, f'<path d="M0 0H210L0 210z" fill="{B}"/><circle cx="148" cy="148" r="44" fill="{R}"/>')
    g += t(1, 1, K, ''.join(f'<rect x="{30+i*54}" y="30" width="42" height="{[60,104,150][i]}" fill="{[R,Y,P][i]}"/>' for i in range(3)))
    g += t(2, 1, Y, f'<path d="M105 18L192 105L105 192L18 105z" fill="{R}"/><path d="M66 106l28 30l52 -58" fill="none" stroke="{P}" stroke-width="20"/>')
    g += t(0, 2, R, f'<path d="M0 105A105 105 0 0 1 210 105z" fill="{K}"/><path d="M0 210A105 105 0 0 1 210 210z" fill="{P}"/>')
    g += t(1, 2, B, f'<circle cx="105" cy="105" r="80" fill="{Y}"/><path d="M105 25A80 80 0 0 1 105 185z" fill="{R}"/><circle cx="105" cy="105" r="28" fill="{B}"/>')
    g += t(2, 2, P, ''.join(f'<rect y="{i*42}" width="210" height="21" fill="{K}"/>' for i in range(5)) + f'<path d="M105 0H210V210A210 210 0 0 1 105 0z" fill="{R}"/>')
    g += '<rect x="48" y="52" width="26" height="526" fill="var(--k)"/>'
    g += '<text x="102" y="148" font-size="96" style="letter-spacing:-4px">beyond</text><text x="102" y="246" font-size="96" style="letter-spacing:-4px">chatbots</text>'
    g += '<text x="106" y="492" font-size="40" style="font-weight:500">agentic AI in a</text><text x="106" y="540" font-size="40" style="font-weight:500">small business</text><text x="106" y="588" font-size="40" style="font-weight:500">workflow</text>'
    g += '<circle cx="160" cy="356" r="54" fill="var(--r)"/><rect x="236" y="302" width="108" height="108" fill="var(--y)"/><path d="M424 302L486 410H362z" fill="var(--b)"/>'
    return page(fonts('family=Lexend:wght@500;800'), css, canvas(g))


# ---------------------------------------------------------------- 37 constructivist wedge
def constructivist():
    css = """
:root{--paper:#ece2cf;--r:#c8281c;--k:#141312;--g:#8d8577}
text{font-family:"Russo One";fill:var(--k)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<path d="M700 -40L1260 -40V700H420z" fill="var(--k)"/>'
    g += '<circle cx="866" cy="330" r="212" fill="var(--paper)"/>'
    g += '<g transform="rotate(-21 600 315)">'
    g += '<path d="M-140 206L826 296L-140 424z" fill="var(--r)"/>'
    g += '<path d="M860 60H1400V96H860zM900 116H1400V132H900z" fill="var(--r)"/><path d="M-140 470H520V486H-140zM-140 504H440V540H-140z" fill="var(--k)"/><path d="M820 560H1400V604H820z" fill="var(--paper)"/>'
    g += '<text x="66" y="186" font-size="116" textLength="600" lengthAdjust="spacingAndGlyphs">OpenCode</text>'
    g += '<text x="40" y="331" font-size="42" style="fill:var(--paper)">The open source agent</text>'
    g += '<text x="846" y="597" font-size="36" style="fill:var(--k)">Any model</text>'
    g += '</g>'
    g += icon('opencode', 792, 236, 190, 'var(--k)')
    return page(fonts('family=Russo+One'), css, canvas(g))


# ---------------------------------------------------------------- 42 baggage scanner
def xray():
    css = """
:root{--paper:#f7fafb;--or:#f08a24;--gr:#58b158;--bl:#2d6fc4;--dk:#123a7a;--red:#e0222b;--ink:#0f2438;--belt:#26323c}
text{font-family:"Chakra Petch";font-weight:700;fill:var(--ink)}
.m{mix-blend-mode:multiply}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/><rect y="566" width="1200" height="64" fill="var(--belt)"/>'
    for x in range(0, 1200, 46):
        g += f'<circle cx="{x+20}" cy="598" r="15" fill="none" stroke="#4d5d69" stroke-width="5"/>'
    g += '<g class="m">'
    # case
    g += '<g class="m"><rect x="560" y="160" width="586" height="396" rx="52" fill="#f7c98f"/><rect x="584" y="184" width="538" height="348" rx="36" fill="#fbe2c1"/></g>'
    g += '<path class="m" d="M752 160V104a22 22 0 0 1 22 -22h158a22 22 0 0 1 22 22V160" fill="none" stroke="var(--bl)" stroke-width="20"/>'
    g += '<g class="m" fill="var(--bl)"><circle cx="640" cy="556" r="20"/><circle cx="1066" cy="556" r="20"/><rect x="556" y="344" width="594" height="9"/></g>'
    # contents, by material
    g += '<g class="m" transform="rotate(-9 700 262)"><rect x="608" y="206" width="176" height="114" rx="8" fill="#9ed29e"/><path d="M608 210L696 276L784 210" fill="none" stroke="var(--gr)" stroke-width="10"/></g>'
    g += '<g class="m" transform="rotate(7 1010 260)"><rect x="938" y="200" width="150" height="130" rx="10" fill="#f6b469"/><rect x="938" y="200" width="150" height="34" fill="var(--or)"/>' + ''.join(f'<rect x="{956+i*32}" y="{252+j*34}" width="20" height="20" fill="var(--or)"/>' for i in range(4) for j in range(2)) + '</g>'
    g += '<g class="m" transform="translate(668,452)"><path d="' + 'M' + 'L'.join(f'{(66 if (i//2)%2==0 else 50)*math.cos(math.pi*i/10+.08):.1f} {(66 if (i//2)%2==0 else 50)*math.sin(math.pi*i/10+.08):.1f}' for i in range(20)) + 'zM22 0a22 22 0 1 0 -44 0a22 22 0 1 0 44 0z" fill="#7aa6de" fill-rule="evenodd"/></g>'
    g += '<g class="m" transform="translate(800,372)"><path d="M0 60c0 -66 152 -66 152 0c0 44 -48 56 -88 50l-38 26l4 -36c-18 -8 -30 -20 -30 -40z" fill="#9ed29e"/></g>'
    # the bad one
    g += '<g class="m" transform="translate(1016,462) rotate(-16)"><path d="M-10 -84V8a34 34 0 0 0 68 0V-14L34 10" fill="none" stroke="var(--dk)" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><circle cx="-10" cy="-94" r="15" fill="none" stroke="var(--dk)" stroke-width="11"/></g>'
    g += '</g>'
    g += '<rect x="934" y="350" width="184" height="170" fill="none" stroke="var(--red)" stroke-width="9"/>'
    g += '<text x="56" y="148" font-size="90">OpenClaw</text><text x="56" y="240" font-size="90">skills</text>'
    g += '<text x="58" y="324" font-size="42">Security-checked picks</text><text x="58" y="374" font-size="42">for small business</text>'
    g += '<text x="58" y="478" font-size="34" style="fill:var(--red)">One audit found 341 malicious</text><text x="58" y="520" font-size="34" style="fill:var(--red)">skills on ClawHub</text>'
    return page(fonts('family=Chakra+Petch:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 43 pocket calculator, West German manners
def calculator():
    css = """
:root{--paper:#dfe0dc;--body:#1d1d1f;--body2:#0c0c0d;--b1:#3b3c40;--b1s:#111;--br:#7b4a2e;--yel:#f3c01c;--lcd:#b9c4a6;--ink:#1d1d1f;--red:#cf3a24;--grn:#4a8a57;--sh:#c3c4bf}
text{font-family:"Schibsted Grotesk";font-weight:700;fill:var(--ink)}
.d{font-family:"DSEG7","Doto";font-weight:900}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<rect x="700" y="30" width="412" height="640" rx="26" fill="var(--sh)"/><rect x="686" y="22" width="412" height="640" rx="26" fill="var(--body)"/>'
    g += '<rect x="716" y="54" width="352" height="112" rx="8" fill="var(--body2)"/><rect x="728" y="66" width="328" height="88" rx="4" fill="var(--lcd)"/>'
    g += '<text class="d" x="1042" y="134" font-size="76" text-anchor="end">$0.50</text>'
    keys = [['7', '8', '9', '÷'], ['4', '5', '6', '×'], ['1', '2', '3', '-'], ['0', '.', '=', '+']]
    for r, row in enumerate(keys):
        for c, k in enumerate(row):
            x, y = 764 + c*86, 228 + r*96
            f = 'var(--yel)' if k == '=' else ('var(--br)' if c == 3 else 'var(--b1)')
            g += f'<circle cx="{x}" cy="{y+5}" r="35" fill="var(--body2)"/><circle cx="{x}" cy="{y}" r="35" fill="{f}"/><text x="{x}" y="{y+11}" font-size="33" text-anchor="middle" style="fill:{"var(--ink)" if k=="=" else "#f2f2ee"};font-weight:500">{k}</text>'
    g += '<text x="64" y="134" font-size="74" style="letter-spacing:-3px">Claude Code</text><text x="64" y="212" font-size="74" style="letter-spacing:-3px">+ Opencode Zen</text>'
    g += '<text x="66" y="272" font-size="38" style="font-weight:500">What a session costs on Sonnet 5</text>'
    for i, (a, b, c) in enumerate((('Light', '$0.17 to $0.33', 'var(--grn)'), ('Medium', '$0.50 to $1.00', 'var(--yel)'), ('Heavy', '$1.33 to $2.67', 'var(--red)'))):
        y = 366 + i*78
        g += f'<path d="M66 {y-50}H610" stroke="var(--ink)" stroke-width="3"/><circle cx="84" cy="{y-13}" r="15" fill="{c}"/><text x="118" y="{y}" font-size="42">{a}</text><text x="610" y="{y}" font-size="42" text-anchor="end">{b}</text>'
    g += '<path d="M66 550H610" stroke="var(--ink)" stroke-width="3"/>'
    return page(fonts('family=Schibsted+Grotesk:wght@500;700&family=Doto:wght@900'), css, canvas(g))


# ---------------------------------------------------------------- 45 fuel gauge
def gauge():
    css = """
:root{--paper:#7c1f2b;--p2:#621722;--face:#141414;--cream:#f2e6c9;--chr:#d8dad7;--chr2:#8f9492;--or:#f1662a;--dim:#6d6553}
text{font-family:"Saira Semi Condensed";font-weight:700;fill:var(--cream)}
"""
    cx, cy = 852, 352
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    for y in range(0, 630, 18):
        g += f'<path d="M0 {y}H1200" stroke="var(--p2)" stroke-width="5"/>'
    g += f'<circle cx="{cx+8}" cy="{cy+12}" r="306" fill="#4b1019"/><circle cx="{cx}" cy="{cy}" r="306" fill="var(--chr)"/><circle cx="{cx}" cy="{cy}" r="290" fill="var(--chr2)"/><circle cx="{cx}" cy="{cy}" r="278" fill="var(--face)"/>'
    ang = lambda v: math.radians(210 - 240*v/3000)
    pt = lambda v, r: (cx + r*math.cos(ang(v)), cy - r*math.sin(ang(v)))
    for v in range(0, 3001, 100):
        a, b = pt(v, 250), pt(v, 226 if v % 500 else 208)
        g += f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="var(--cream)" stroke-width="{4 if v%500 else 9}"/>'
    for v in (0, 1000, 3000):
        x, y = pt(v, 166); g += f'<text x="{x:.0f}" y="{y+15:.0f}" font-size="42" text-anchor="middle">{v:,}</text>'
    # lost range
    p = [pt(v, 262) for v in (1900, 3000)]
    g += f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}A262 262 0 0 1 {p[1][0]:.1f} {p[1][1]:.1f}" fill="none" stroke="var(--or)" stroke-width="14"/>'
    n = pt(1900, 232); w1 = (cx + 15*math.sin(ang(1900)), cy + 15*math.cos(ang(1900))); w2 = (cx - 15*math.sin(ang(1900)), cy - 15*math.cos(ang(1900)))
    g += f'<path d="M{w1[0]:.1f} {w1[1]:.1f}L{n[0]:.1f} {n[1]:.1f}L{w2[0]:.1f} {w2[1]:.1f}z" fill="var(--or)"/><circle cx="{cx}" cy="{cy}" r="38" fill="var(--chr2)"/><circle cx="{cx}" cy="{cy}" r="24" fill="var(--face)"/>'
    g += f'<text x="{cx}" y="{cy+126}" font-size="40" text-anchor="middle">AI Credits</text><text x="{cx}" y="{cy+172}" font-size="32" text-anchor="middle" style="fill:#cbbd98">per Business seat</text>'
    g += icon('githubcopilot', 60, 56, 92, 'var(--cream)')
    g += '<text x="58" y="254" font-size="80">Copilot</text><text x="58" y="336" font-size="80">credits</text><text x="58" y="418" font-size="80">after Sept 1</text>'
    g += '<text x="60" y="504" font-size="41" style="fill:#f5b48f">Business: 3,000 to 1,900</text><text x="60" y="556" font-size="41" style="fill:#f5b48f">Enterprise: 7,000 to 3,900</text>'
    return page(fonts('family=Saira+Semi+Condensed:wght@700'), css, canvas(g))


# ---------------------------------------------------------------- 48 one door, six locks
def locks():
    css = """
:root{--paper:#f3d9e0;--door:#4b4fa8;--door2:#3c4090;--fr:#fbf6ee;--fr2:#d9cfd0;--br:#e6b84a;--br2:#a97d20;--st:#d4dade;--st2:#8b969d;--ink:#1c1b33;--red:#e0483a}
text{font-family:"Gabarito";font-weight:800;fill:var(--ink)}
"""
    g = '<rect width="1200" height="630" fill="var(--paper)"/>'
    g += '<rect x="0" y="0" width="716" height="630" fill="var(--door)"/><rect x="60" y="44" width="560" height="252" fill="none" stroke="var(--door2)" stroke-width="10"/><rect x="60" y="336" width="560" height="340" fill="none" stroke="var(--door2)" stroke-width="10"/>'
    g += '<rect x="716" y="0" width="10" height="630" fill="var(--ink)"/><rect x="726" y="0" width="148" height="630" fill="var(--fr)"/><rect x="858" y="0" width="16" height="630" fill="var(--fr2)"/>'
    g += '<text x="92" y="140" font-size="78" style="fill:#fff">Vibe-coding</text><text x="92" y="224" font-size="78" style="fill:#fff">security</text>'
    g += '<text x="92" y="420" font-size="46" style="fill:#fff;font-weight:600">Six locks to</text><text x="92" y="472" font-size="46" style="fill:#fff;font-weight:600">fit before you</text><text x="92" y="524" font-size="46" style="fill:#fff;font-weight:600">launch</text>'
    S = 'stroke="var(--ink)" stroke-width="5" stroke-linejoin="round"'
    L = ['Secrets', 'Auth', 'Input', 'Defaults', 'Packages', 'Logging']
    def lock(k, y):
        if k == 0: return f'<rect x="630" y="{y-34}" width="76" height="68" rx="8" fill="var(--br)" {S}/><circle cx="668" cy="{y-6}" r="9" fill="var(--ink)"/><path d="M663 {y-4}h10l4 24h-18z" fill="var(--ink)"/><rect x="706" y="{y-16}" width="50" height="32" fill="var(--st)" {S}/><rect x="742" y="{y-34}" width="36" height="68" rx="6" fill="var(--br)" {S}/>'
        if k == 1: return f'<rect x="560" y="{y-11}" width="226" height="22" rx="11" fill="var(--st)" {S}/><rect x="584" y="{y-28}" width="30" height="56" rx="5" fill="var(--st2)" {S}/><rect x="664" y="{y-28}" width="30" height="56" rx="5" fill="var(--st2)" {S}/><rect x="746" y="{y-28}" width="30" height="56" rx="5" fill="var(--st2)" {S}/><path d="M640 {y}v34" stroke="var(--ink)" stroke-width="15" stroke-linecap="round"/><path d="M640 {y}v34" stroke="var(--st)" stroke-width="7" stroke-linecap="round"/>'
        if k == 2:
            ch = ''.join(f'<ellipse cx="{672+i*17}" cy="{y+22*math.sin(math.pi*i/5):.1f}" rx="13" ry="7.5" fill="none" stroke="var(--br2)" stroke-width="6"/>' for i in range(6))
            return f'<rect x="572" y="{y-18}" width="96" height="36" rx="8" fill="var(--br)" {S}/><path d="M588 {y}h62" stroke="var(--ink)" stroke-width="8" stroke-linecap="round"/>{ch}<rect x="756" y="{y-22}" width="38" height="44" rx="6" fill="var(--br)" {S}/>'
        if k == 3: return f'<circle cx="662" cy="{y}" r="36" fill="var(--st)" {S}/><path d="M662 {y}m0 -24v48" stroke="var(--ink)" stroke-width="15" stroke-linecap="round"/><rect x="700" y="{y-13}" width="52" height="26" fill="var(--st2)" {S}/><rect x="742" y="{y-34}" width="36" height="68" rx="6" fill="var(--st)" {S}/>'
        if k == 4: return f'<path d="M618 {y-16}h130v22H618z" fill="var(--st)" {S}/><rect x="744" y="{y-24}" width="40" height="40" rx="6" fill="var(--st)" {S}/><path d="M690 {y+12}v-18a22 22 0 0 1 44 0v18" fill="none" stroke="var(--ink)" stroke-width="15"/><path d="M690 {y+12}v-18a22 22 0 0 1 44 0v18" fill="none" stroke="var(--st)" stroke-width="6"/><rect x="680" y="{y+4}" width="64" height="42" rx="7" fill="var(--red)" {S}/>'
        pads = ''.join(f'<circle cx="{643+i*19}" cy="{y-16+j*17}" r="5" fill="var(--st)"/>' for i in range(3) for j in range(3))
        return f'<rect x="624" y="{y-40}" width="76" height="74" rx="10" fill="var(--ink)"/>{pads}<rect x="702" y="{y-12}" width="50" height="24" fill="var(--st2)" {S}/><rect x="742" y="{y-32}" width="36" height="64" rx="6" fill="var(--st)" {S}/>'
    for k in range(6):
        y = 64 + k*100
        g += lock(k, y) + f'<text x="904" y="{y+18}" font-size="54">{L[k]}</text>'
    return page(fonts('family=Gabarito:wght@600;800'), css, canvas(g))


JOBS = {'pegboard': pegboard, 'jukebox': jukebox, 'groovy': groovy, 'bauhaus': bauhaus, 'constructivist': constructivist, 'xray': xray, 'calculator': calculator, 'gauge': gauge, 'locks': locks}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        render('redo-' + n, JOBS[n]())
