# Cover for the "contribute without coding" post: a street flyer stapled to a wooden pole, tear-off strips named after real open tasks.
# Reference direction (2026-12-25): lost-cat and guitar-lesson flyers with tear-off tabs; drawn for this post.
# Run from tools/covers: python cover_flyer.py, then fussybowerbird check out2/flyer.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bowlby+One&family=Overpass:wght@700;800&display=block">'
CSS = """
:root{--sky:#ffb3c7;--pole:#8a4b2a;--pole2:#6d3819;--pole3:#a35f39;--sheet:#fffdf4;--cut:#c9bfa6;--ink:#1d2a5c;--red:#e2382d;--steel:#8d95a6;--head:"Bowlby One",sans-serif;--text:"Overpass",sans-serif}
svg{position:absolute;inset:0}
.h{font-family:var(--head);font-size:64px;fill:var(--ink)}.s{font-family:var(--text);font-size:31px;font-weight:700;fill:var(--ink)}
.f{font-family:var(--head);font-size:60px;fill:var(--red);text-anchor:middle}.b{font-family:var(--text);font-size:30px;font-weight:800;fill:var(--ink);text-anchor:middle}
.t{font-family:var(--text);font-size:23px;font-weight:800;fill:var(--ink)}
"""
TABS = ['Test on a Mac', 'Translate', 'Draw a cover', 'Write a rule', 'Add labels', 'Write a guide', 'Light theme']
TORN = 4
X0, W, TOP, BOT = 646, 68, 352, 548

def strips():
    out = ''
    for i, name in enumerate(TABS):
        x = X0 + i * W
        if i == TORN:
            out += f'<path d="M{x} {TOP - 2}H{x + W}V{TOP + 12}L{x + 52} {TOP + 6}L{x + 38} {TOP + 17}L{x + 22} {TOP + 8}L{x + 9} {TOP + 16}L{x} {TOP + 9}Z" fill="var(--sheet)"/>'
            continue
        out += f'<rect x="{x}" y="{TOP - 2}" width="{W}" height="{BOT - TOP}" fill="var(--sheet)"/>'
        out += f'<path d="M{x + W} {TOP}V{BOT - 2}M{x} {TOP}V{BOT - 2}" stroke="var(--cut)" stroke-width="3"/>'
        out += f'<text class="t" transform="translate({x + 27} {TOP + 18}) rotate(90)">{name}</text>'
    return out

HEAD = ['No code?', 'You can', 'still help']
SUB = ['Real tasks in four small', 'open-source tools']
body = f'''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--sky)"/>
<rect x="744" width="280" height="630" fill="var(--pole)"/><rect x="964" width="60" height="630" fill="var(--pole2)"/><rect x="744" width="26" height="630" fill="var(--pole3)"/>
<path d="M800 0V60M850 570V630M905 560V630M930 0V46" stroke="var(--pole2)" stroke-width="5" stroke-linecap="round"/>
<g transform="rotate(-2 884 320)"><rect x="{X0}" y="72" width="{W * 7}" height="{TOP - 72}" fill="var(--sheet)"/>{strips()}
<text class="f" x="884" y="172">Help wanted</text><text class="b" x="884" y="238">Testers, translators, artists</text><text class="b" x="884" y="280">No experience in Rust needed</text>
<path d="M{X0 + 8} {TOP - 6}H{X0 + W * 7 - 8}" stroke="var(--cut)" stroke-width="3" stroke-dasharray="9 8"/>
<path d="M800 88h34M934 88h34" stroke="var(--steel)" stroke-width="7" stroke-linecap="round"/></g>
{''.join(f'<text class="h" x="56" y="{186 + 82 * i}">{t}</text>' for i, t in enumerate(HEAD))}{''.join(f'<text class="s" x="58" y="{424 + 42 * i}">{t}</text>' for i, t in enumerate(SUB))}</svg>'''

if __name__ == '__main__':
    render('flyer', page(FONTS, CSS, body))
