# Cover for the Ollama pulls post: four pub hand pumps ("pulls"), each pint filled to its family's measured share of new
# pulls, 1 to 23 December 2026. SHARE holds the numbers; the fullest glass is the largest share.
# Reference direction (2026-12-23): British pub hand pumps, pump clips and gilded fascia lettering; drawn for this post, no real brands' artwork.
# Run from tools/covers: python cover_pumps.py, then fussybowerbird check out2/pumps.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bevan&family=Bitter:wght@600;700&display=block">'
SHARE = [('Qwen', 48.5, 24), ('Gemma', 8.6, 0), ('Meta', 8.0, 0), ('DeepSeek', 2.6, 0)]
CLIP = {  # outline round (0,0), fill
    'Qwen': ('M-78 -62H78V6C78 52 36 72 0 88C-36 72 -78 52 -78 6Z', '#c8452d'),
    'Gemma': ('M0 -88L88 0L0 88L-88 0Z', '#2f5d8c'),
    'Meta': ('M-88 0A88 70 0 1 1 88 0A88 70 0 1 1 -88 0Z', '#8a6a1f'),
    'DeepSeek': ('M-84 -56H84V56H-84Z', '#4b3a63')}
BAR = 540
G0, G1 = BAR - 14, BAR - 226  # inside bottom, brim
FULL = 200


def pump(x, name, share, tilt):
    d, c = CLIP[name]
    handle = (f'<g transform="translate(0 14) rotate({tilt} 0 392)"><path d="M-9 392V318h18v74z" fill="var(--brass)"/>'
              '<path d="M-13 322C-20 280 -26 236 -19 204C-15 184 15 184 19 204C26 236 20 280 13 322Z" fill="var(--wood-2)"/>'
              '<path d="M-19 226h38M-15 300h30" stroke="var(--brass)" stroke-width="7"/><circle cy="186" r="13" fill="var(--brass)"/></g>')
    base = (f'<path d="M-24 {BAR}V392q0-20 24-20t24 20V{BAR}z" fill="var(--brass)"/><path d="M-10 {BAR}V396h9V{BAR}z" fill="var(--brass-2)"/>'
            f'<path d="M-42 {BAR}v-16h84v16z" fill="var(--brass)"/>')
    size = {'DeepSeek': 28, 'Gemma': 29}.get(name, 40)
    clip = (f'<g transform="translate(0 424)"><path d="{d}" fill="{c}" stroke="var(--cream)" stroke-width="7" stroke-linejoin="round"/>'
            f'<text y="{4 if name != "Qwen" else -2}" text-anchor="middle" style="font-size:{size}px" class="n">{name}</text>'
            f'<text y="{36 if name != "Qwen" else 40}" text-anchor="middle" class="p">{share:.0f}%</text></g>')
    h = FULL * share / SHARE[0][1]
    top = G0 - h
    w = lambda y: 34 + 9 * (G0 - y) / FULL  # half width of the glass at height y
    foam = min(26, h * .45)
    gx = 137
    glass = (f'<g transform="translate({gx} 0)"><path d="M-{w(G0):.1f} {G0}L-{w(top):.1f} {top:.1f}H{w(top):.1f}L{w(G0):.1f} {G0}z" fill="var(--ale)"/>'
             f'<path d="M-{w(top+foam):.1f} {top+foam:.1f}L-{w(top):.1f} {top:.1f}H{w(top):.1f}L{w(top+foam):.1f} {top+foam:.1f}z" fill="var(--cream)"/>'
             f'<path d="M-{w(G1):.1f} {G1}L-{w(G0)+5:.1f} {BAR}H{w(G0)+5:.1f}L{w(G1):.1f} {G1}" fill="none" stroke="var(--glass)" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-{w(G0)+3:.1f} {BAR-6}H{w(G0)+3:.1f}" stroke="var(--glass)" stroke-width="12"/></g>')
    return f'<g transform="translate({x} 0)">{handle}{base}{clip}{glass}</g>'


CSS = """
:root{--paper:#17392f;--tile:#1d4639;--grout:#122e26;--wood:#5a2a1c;--wood-2:#7a3b26;--wood-3:#431e14;--brass:#d9a441;--brass-2:#f0cd84;--cream:#fbf3dc;--ale:#c9761c;--glass:#d5e6dc;--sign:"Bevan",serif;--label:"Bitter",serif}
svg{position:absolute;inset:0}text{font-family:var(--label)}
.h{font-family:var(--sign);font-size:92px;fill:var(--brass-2)}.hs{font-family:var(--sign);font-size:92px;fill:var(--wood-3)}
.s{font-size:29px;font-weight:600;fill:var(--cream)}.n{font-family:var(--sign);fill:var(--cream)}.p{font-size:32px;font-weight:700;fill:var(--cream)}
"""
tiles = ''.join(f'<rect x="{x*100-(50 if y%2 else 0)+2}" y="{172+y*46+2}" width="96" height="42" rx="3" fill="var(--tile)"/>' for y in range(8) for x in range(14))
pumps = ''.join(pump(x, *s) for x, s in zip((124, 410, 696, 982), SHARE))
body = f'''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--grout)"/>{tiles}
<rect width="1200" height="162" fill="var(--wood)"/><rect y="162" width="1200" height="12" fill="var(--brass)"/>
<text x="56" y="116" class="hs" transform="translate(5 5)">Ollama pulls</text><text x="56" y="116" class="h">Ollama pulls</text>
<text x="1144" y="78" text-anchor="end" class="s">Who gets the new downloads,</text><text x="1144" y="116" text-anchor="end" class="s">1 to 23 December 2026</text>
{pumps}<rect y="{BAR}" width="1200" height="90" fill="var(--wood)"/><rect y="{BAR}" width="1200" height="14" fill="var(--wood-2)"/><rect y="584" width="1200" height="12" rx="6" fill="var(--brass)"/></svg>'''

if __name__ == '__main__':
    render('pumps', page(FONTS, CSS, body))
