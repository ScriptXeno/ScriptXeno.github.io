# Cover for the GitHub profile widgets post: a club trophy cabinet with nine places, two of them empty but for the dust
# mark and a tag with the real error code. 2 of 9 is the measured share: 447 of 1,983 profiles with live widgets (22.5%).
# Reference direction (2026-12-23): 1950s bowling-club trophy cases and engraved plaques; drawn for this post.
# Run from tools/covers: python cover_cabinet.py, then fussybowerbird check out2/cabinet.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Shrikhand&family=Jost:wght@600;700&display=block">'
CUPS = {  # drawn standing on y=0, about 120 tall
    'cup': '<path d="M-34 -118H34C34 -78 22 -56 8 -50V-28H-8V-50C-22 -56 -34 -78 -34 -118Z"/><path d="M-34 -108C-62 -108 -58 -70 -24 -66M34 -108C62 -108 58 -70 24 -66" fill="none" stroke="currentColor" stroke-width="8"/>',
    'star': '<path d="M0 -124L10 -98L38 -96L16 -78L24 -51L0 -66L-24 -51L-16 -78L-38 -96L-10 -98Z"/><path d="M-6 -62H6L10 -28H-10Z"/>',
    'pin': '<path d="M0 -122C13 -122 15 -106 9 -94C5 -84 20 -72 20 -54C20 -42 14 -32 9 -28H-9C-14 -32 -20 -42 -20 -54C-20 -72 -5 -84 -9 -94C-15 -106 -13 -122 0 -122Z"/>'}
BASE = '<path d="M-26 -28H26V-16H34V0H-34V-16H-26Z"/>'
PLACES = [('cup', 'Stats'), ('star', 'Streak'), (None, '402', 'cup', 'Trophies'), ('pin', 'Views'), ('cup', 'Icons'), ('star', 'Typing'),
          (None, '410', 'pin', 'Counter'), ('star', 'Quotes'), ('cup', 'Banner')]
assert round(9 * 447 / 1983) == sum(p[0] is None for p in PLACES)


def place(i, p):
    x, y = 582 + (i % 3) * 220, 186 + (i // 3) * 178
    label = p[1] if p[0] else p[3]
    plate = f'<rect x="-66" y="15" width="132" height="32" rx="4" fill="var(--brass)"/><text y="39" text-anchor="middle" class="pl">{label}</text>'
    if p[0]:
        art = f'<g fill="var(--gold)" color="var(--gold)">{CUPS[p[0]]}</g><g fill="var(--base)">{BASE}</g><path d="M-16 -110C-15 -92 -11 -80 -6 -72" fill="none" stroke="var(--shine)" stroke-width="6" stroke-linecap="round" opacity="{1 if p[0] == "cup" else 0}"/>'
    else:
        art = (f'<g fill="var(--dust)" color="var(--dust)">{CUPS[p[2]]}{BASE}</g>'
               f'<g transform="rotate(-7 0 -58)"><rect x="-46" y="-84" width="92" height="52" rx="5" fill="var(--paper)"/><text y="-45" text-anchor="middle" class="tag">{p[1]}</text></g>')
    return f'<g transform="translate({x} {y})">{art}{plate}</g>'


CSS = """
:root{--wall:#f0b7a4;--wood:#6b3a22;--wood-2:#8a4e2f;--felt:#1f5a5e;--dust:#2f6f72;--gold:#f2c14e;--shine:#fff1c2;--base:#33190d;--brass:#e8c877;--ink:#33190d;--paper:#fff7e8;--red:#b3261e;--sign:"Shrikhand",serif;--label:"Jost",sans-serif}
svg{position:absolute;inset:0}text{font-family:var(--label)}
.h{font-family:var(--sign);font-size:92px;fill:var(--ink)}.s{font-size:32px;font-weight:600;fill:var(--ink)}.pl{font-size:23px;font-weight:700;fill:var(--ink)}.tag{font-size:40px;font-weight:700;fill:var(--red)}
"""
shelves = ''.join(f'<rect x="452" y="{186+r*178}" width="700" height="12" fill="var(--wood-2)"/>' for r in range(3))
body = f'''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--wall)"/>
<rect x="424" y="22" width="756" height="594" rx="10" fill="var(--wood)"/><rect x="452" y="48" width="700" height="544" fill="var(--felt)"/>{shelves}
{''.join(place(i, p) for i, p in enumerate(PLACES))}
<text class="h" x="36" y="180">Broken</text><text class="h" x="36" y="276">profile</text><text class="h" x="36" y="372">cards</text>
<text class="s" x="44" y="450">Which GitHub README</text><text class="s" x="44" y="492">widgets still work,</text><text class="s" x="44" y="534">and what to swap in</text></svg>'''

if __name__ == '__main__':
    render('cabinet', page(FONTS, CSS, body))
