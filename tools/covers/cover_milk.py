# Cover for the llms.txt adoption post: eleven milk bottles on a doorstep, four with a note in the neck.
# 4 of 11 (36%) is the measured share: 754 of 2,088 developer sites on their own domain that answered.
# Reference direction (2026-12-23): notes left for the milkman, 1960s dairy advertising; drawn for this post.
# Run from tools/covers: python cover_milk.py, then fussybowerbird check out2/milk.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=Figtree:wght@600;700&display=block">'
NOTES = {1, 4, 6, 9}
assert len(NOTES) == round(11 * 754 / 2088)
CAPS = ['--red', '--gold', '--green', '--red', '--gold', '--green', '--gold', '--red', '--green', '--gold', '--red']
GLASS = 'M-17 -226H17V-196C17 -170 41 -160 41 -128V-12Q41 0 29 0H-29Q-41 0 -41 -12V-128C-41 -160 -17 -170 -17 -196Z'
MILK = 'M-34 -124C-33 -150 -12 -164 -10 -186H10C12 -164 33 -150 34 -124V-14Q34 -7 27 -7H-27Q-34 -7 -34 -14Z'


def bottle(i):
    x = 84 + i * 103.2
    if i in NOTES:
        tilt = (-5, 4, -3, 6)[sorted(NOTES).index(i)]
        top = (f'<g transform="rotate({tilt} 0 -214)"><path d="M-46 -318H46V-226H-46Z" fill="var(--paper)"/><path d="M-12 -228H12L7 -186H-7Z" fill="var(--paper-2)"/>'
               '<text y="-282" text-anchor="middle" class="n">llms</text><text y="-254" text-anchor="middle" class="n">.txt</text></g>')
    else:
        top = f'<path d="M-22 -234Q-22 -242 -14 -242H14Q22 -242 22 -234V-214H-22Z" fill="var({CAPS[i]})"/>'
    return (f'<g transform="translate({x:.0f} 548)"><path d="{GLASS}" fill="var(--glass)"/><path d="{MILK}" fill="var(--milk)"/>{top}'
            '<path d="M-24 -112V-34" stroke="var(--glass)" stroke-width="7" stroke-linecap="round"/></g>')


CSS = """
:root{--wall:#1c4f9c;--step:#d9c9ae;--step-2:#b8a585;--glass:#a9cdf0;--milk:#fffdf6;--red:#e2442f;--gold:#f5b82e;--green:#2f9d63;--paper:#ffe98a;--paper-2:#e8c95a;--ink:#14264a;--sign:"Bagel Fat One",sans-serif;--label:"Figtree",sans-serif}
svg{position:absolute;inset:0}
.h{font-family:var(--sign);font-size:112px;fill:var(--milk)}.s{font-family:var(--label);font-size:33px;font-weight:600;fill:var(--milk)}.n{font-family:var(--label);font-size:30px;font-weight:700;fill:var(--ink)}
"""
body = f'''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--wall)"/>
<rect y="532" width="1200" height="98" fill="var(--step)"/><rect y="578" width="1200" height="52" fill="var(--step-2)"/>
{''.join(bottle(i) for i in range(11))}
<text class="h" x="42" y="128">Who has an llms.txt?</text><text class="s" x="48" y="186">36% of the developer sites behind top npm and PyPI packages</text></svg>'''

if __name__ == '__main__':
    render('milk', page(FONTS, CSS, body))
