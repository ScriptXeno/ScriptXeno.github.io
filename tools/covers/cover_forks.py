# Cover for the Hugging Face pickle post: four forks standing in a row, one with a gherkin on it.
# 1 of 4 is the measured share: 603,630 of 2,627,170 public models with weights contain a pickle file (23.0%), without
# the 99,048 automated BlockAssist uploads.
# Reference direction (2026-12-23): 1960s Scandinavian kitchen posters, flat cut-paper cutlery; drawn for this post.
# Run from tools/covers: python cover_forks.py, then fussybowerbird check out2/forks.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chicle&family=Outfit:wght@600;700&display=block">'
assert round(4 * 603630 / 2627170) == 1
FORK = ('M-46 0V-128Q-46 -138 -39 -138T-32 -128V-36H-20V-128Q-20 -138 -13 -138T-6 -128V-36H6V-128Q6 -138 13 -138T20 -128V-36H32V-128Q32 -138 39 -138T46 -128V0'
        'Q46 44 14 58L20 300H-20L-14 58Q-46 44 -46 0Z')


def gherkin():
    bumps = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="4.5" fill="var(--{c})"/>' for x, y, c in
                    ((-92, -4, 'd'), (-66, 22, 'd'), (-58, -24, 'l'), (-28, 8, 'd'), (-14, -28, 'l'), (10, 26, 'd'), (30, -10, 'l'), (52, 18, 'd'), (72, -22, 'l'), (92, 6, 'd')))
    return ('<g transform="translate(0 -104) rotate(-9)"><path d="M-128 10Q-134 -36 -86 -44Q-20 -58 60 -50Q124 -44 130 -8Q132 34 82 42Q0 56 -74 46Q-122 40 -128 10Z" fill="var(--g)"/>'
            f'<path d="M-104 -14Q-60 -36 20 -36" fill="none" stroke="var(--l)" stroke-width="9" stroke-linecap="round"/>{bumps}<path d="M128 -8Q146 -14 150 -28" fill="none" stroke="var(--d)" stroke-width="9" stroke-linecap="round"/></g>')


CSS = """
:root{--wall:#cbb8f0;--ink:#2c1a4d;--g:#4f8a2c;--d:#2f5c1b;--l:#93c25c;--sign:"Chicle",serif;--label:"Outfit",sans-serif}
svg{position:absolute;inset:0}
.h{font-family:var(--sign);font-size:86px;fill:var(--ink)}.s{font-family:var(--label);font-size:32px;font-weight:600;fill:var(--ink)}
"""
body = f'''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--wall)"/>
{''.join(f'<g transform="translate({172 + i * 285} 390)"><path d="{FORK}" fill="var(--ink)"/>{gherkin() if i == 2 else ""}</g>' for i in range(4))}
<text class="h" x="62" y="112">Is there a pickle in your AI model?</text><text class="s" x="64" y="172">Nearly one in four on Hugging Face has a file that can run code</text></svg>'''

if __name__ == '__main__':
    render('forks', page(FONTS, CSS, body))
