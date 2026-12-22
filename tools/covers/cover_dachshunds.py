# Cover for the AVIF / WebP / JPEG XL / JPEG benchmark: four dachshunds, nose to tail as long as the median file size at
# the same measured quality as JPEG 80 (JPEG 100, WebP 94, AVIF 79, JPEG XL 74; encoder defaults, 65 photos).
# Reference direction (2026-12-23): 1960s picture-book animals in flat gouache shapes; drawn for this post.
# Run from tools/covers: python cover_dachshunds.py, then fussybowerbird check out2/dachshunds.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rammetto+One&family=Karla:wght@700&display=block">'
SIZES = [('JPEG', 100, '#7a3f1d', '#4e2510'), ('WebP', 94, '#b5562b', '#7d3414'), ('AVIF', 79, '#2f2a28', '#8f4a22'), ('JPEG XL', 74, '#8c5a3c', '#583420')]
FULL = 690


def dog(y, name, pct, coat, ear):
    L = FULL * pct / 100
    leg = lambda x: f'<path d="M{x} -44h24v36q0 8 -8 8h-24q0 -10 8 -12z" fill="{coat}"/>'
    return (f'<g transform="translate(470 {y})"><ellipse cx="{L/2:.0f}" cy="2" rx="{L/2-10:.0f}" ry="9" fill="var(--shade)"/>'
            f'<path d="M{L-62:.0f} -70Q{L-22:.0f} -74 {L-6:.0f} -112" fill="none" stroke="{coat}" stroke-width="12" stroke-linecap="round"/>'
            f'{leg(112)}{leg(150)}{leg(L-120)}{leg(L-82)}'
            f'<rect x="84" y="-92" width="{L-134:.0f}" height="64" rx="32" fill="{coat}"/>'
            f'<path d="M84 -60L66 -104L118 -112L140 -84z" fill="{coat}"/><circle cx="82" cy="-106" r="30" fill="{coat}"/>'
            f'<path d="M84 -126Q40 -118 10 -108Q-2 -104 0 -94Q2 -84 16 -84H86z" fill="{coat}"/><circle cx="9" cy="-101" r="9" fill="var(--ink)"/>'
            f'<circle cx="62" cy="-111" r="5" fill="var(--cream)"/><path d="M84 -126Q116 -130 118 -92Q118 -66 102 -64Q86 -64 86 -90z" fill="{ear}"/>'
            f'<path d="M122 -92v62" stroke="var(--red)" stroke-width="11"/>'
            f'<text x="{(L+84)/2:.0f}" y="-46" text-anchor="middle" class="d">{name} {pct}</text></g>')


CSS = """
:root{--paper:#f3c33c;--shade:#dba722;--ink:#231512;--cream:#fff6dc;--red:#d8342a;--sign:"Rammetto One",sans-serif;--label:"Karla",sans-serif}
svg{position:absolute;inset:0}.h{font-family:var(--sign);font-size:66px;fill:var(--ink)}.s{font-family:var(--label);font-weight:700;font-size:31px;fill:var(--ink)}.d{font-family:var(--sign);font-size:33px;fill:var(--cream)}
"""
body = f'''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--paper)"/>
{''.join(dog(156 + i*148, *s) for i, s in enumerate(SIZES))}
<text class="h" x="44" y="136">Same</text><text class="h" x="44" y="212">photo,</text><text class="h" x="44" y="288">shorter</text><text class="h" x="44" y="364">file</text>
<text class="s" x="48" y="446">File size at the same</text><text class="s" x="48" y="486">measured quality,</text><text class="s" x="48" y="526">JPEG 80 = 100</text></svg>'''

if __name__ == '__main__':
    render('dachshunds', page(FONTS, CSS, body))
