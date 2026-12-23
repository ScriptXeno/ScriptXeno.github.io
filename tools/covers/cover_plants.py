# Cover for the self-hosted apps post: three potted plants on a sill, one dead.
# 1 of 3 is the measured share: 322 of 979 GitHub apps on the awesome-selfhosted list in April 2022 have stopped (32.9%).
# Reference direction (2026-12-23): mid-century botanical wallpaper, flat gouache shapes; drawn for this post.
# Run from tools/covers: python cover_plants.py, then fussybowerbird check out2/plants.html
import math
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chelsea+Market&family=Outfit:wght@600;700&display=block">'
assert round(3 * 322 / 979) == 1


def leaf(a, l, w, c, y=-150):
    return f'<g transform="translate(0 {y}) rotate({a})"><path d="M0 0Q{w} {-l * .45} 0 {-l}Q{-w} {-l * .45} 0 0Z" fill="var(--{c})"/><path d="M0 -6V{-l * .82}" stroke="var(--vein)" stroke-width="3" stroke-linecap="round"/></g>'


def pot(c, d):
    return f'<path d="M-84 -132H84L64 0H-64Z" fill="var(--{c})"/><rect x="-96" y="-164" width="192" height="40" rx="6" fill="var(--{d})"/>'


rubber = ''.join(leaf(a, l, 74, c) for a, l, c in ((-74, 150, 'g2'), (74, 150, 'g2'), (-44, 200, 'g1'), (44, 200, 'g1'), (-15, 226, 'g2'), (17, 222, 'g1')))
snake = ''.join(f'<g transform="translate({x} -150) rotate({a})"><path d="M-17 0Q-26 {-h * .6} 0 {-h}Q26 {-h * .6} 17 0Z" fill="var(--g1)"/><path d="M-7 0Q-11 {-h * .55} 0 {-h * .86}Q11 {-h * .55} 7 0Z" fill="var(--g3)"/></g>' for x, a, h in ((-52, -16, 170), (52, 16, 176), (-26, -7, 222), (28, 7, 212), (0, 0, 246)))
dead = ('<path d="M0 -156Q-4 -240 -34 -272Q-70 -304 -112 -262" fill="none" stroke="var(--twig)" stroke-width="9" stroke-linecap="round"/><path d="M-2 -200Q20 -262 66 -262Q104 -258 116 -214" fill="none" stroke="var(--twig)" stroke-width="8" stroke-linecap="round"/><path d="M-6 -230Q-4 -300 14 -324" fill="none" stroke="var(--twig)" stroke-width="7" stroke-linecap="round"/>'
        + ''.join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0Q22 34 0 78Q-22 34 0 0Z" fill="var(--{c})"/></g>' for x, y, a, c in ((-112, -264, 14, 'dry'), (-66, -290, 8, 'dry2'), (116, -216, -8, 'dry'), (72, -262, 4, 'dry2')))
        + '<g transform="translate(150 -6) rotate(82)"><path d="M0 0Q18 28 0 62Q-18 28 0 0Z" fill="var(--dry)"/></g><g transform="translate(-116 -6) rotate(96)"><path d="M0 0Q16 26 0 56Q-16 26 0 0Z" fill="var(--dry2)"/></g>')

CSS = """
:root{--wall:#f6a78f;--ink:#17392c;--sill:#fff3e0;--sill2:#e2c9a8;--g1:#1f6b45;--g2:#2f8a58;--g3:#c5d86d;--vein:#17513a;--twig:#6b4a2f;--dry:#a8743a;--dry2:#8c5a2b;--p1:#23508e;--p1d:#1a3d6e;--p2:#fffaf0;--p2d:#e9dcc4;--p3:#c7472e;--p3d:#a13620;--sign:"Chelsea Market",sans-serif;--label:"Outfit",sans-serif}
svg{position:absolute;inset:0}
.h{font-family:var(--sign);font-size:72px;fill:var(--ink)}.s{font-family:var(--label);font-size:31px;font-weight:600;fill:var(--ink)}
"""
body = f'''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--wall)"/>
<rect y="566" width="1200" height="26" fill="var(--sill)"/><rect y="592" width="1200" height="38" fill="var(--sill2)"/>
<g transform="translate(560 566) scale(.86)">{rubber}{pot('p1', 'p1d')}</g><g transform="translate(800 566) scale(.86)">{snake}{pot('p2', 'p2d')}</g><g transform="translate(1040 566) scale(.86)">{dead}{pot('p3', 'p3d')}</g>
<text class="h" x="52" y="118">Is your self-hosted</text><text class="h" x="52" y="204">app still alive?</text>
<text class="s" x="54" y="300">Of 979 apps listed</text><text class="s" x="54" y="340">in 2022, a third</text><text class="s" x="54" y="380">have stopped</text></svg>'''

if __name__ == '__main__':
    render('plants', page(FONTS, CSS, body))
