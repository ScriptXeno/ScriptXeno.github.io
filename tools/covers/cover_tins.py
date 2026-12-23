# Cover for the Hugging Face licence post: seven food tins, four with no label.
# 4 of 7 is 57.1%, the measured share: 1,501,298 of 2,627,170 public models with weights state no licence (57.1%).
# Reference direction (2026-12-23): 1950s grocery advertising, flat tins with paper labels; drawn for this post.
# Run from tools/covers: python cover_tins.py, then fussybowerbird check out2/tins.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Galindo&family=Outfit:wght@600;700;800&display=block">'
assert round(100 * 4 / 7, 1) == round(100 * 1501298 / 2627170, 1) == 57.1


def tin(i, label):
    x = 96 + i * 168
    ribs = ''.join(f'<rect x="-68" y="{y}" width="136" height="7" fill="var(--rib)"/>' for y in range(-206, -30, 22)) if not label else ''
    paper = ''
    if label:
        text, colour, ink = label
        paper = (f'<rect x="-70" y="-214" width="140" height="190" fill="var(--{colour})"/><rect x="-70" y="-198" width="140" height="7" fill="var(--paper)"/><rect x="-70" y="-47" width="140" height="7" fill="var(--paper)"/>'
                 f'<circle cx="0" cy="-119" r="56" fill="var(--paper)"/><text class="l" y="-109" text-anchor="middle" style="font-size:{26 if len(text) > 5 else 34}px" fill="var(--{ink})">{text}</text>')
    return (f'<g transform="translate({x} 556)"><rect x="-70" y="-232" width="140" height="232" fill="var(--tin)"/>{ribs}<rect x="-70" y="-232" width="16" height="232" fill="var(--lit)" opacity=".7"/>{paper}'
            '<rect x="-75" y="-246" width="150" height="20" rx="8" fill="var(--rim)"/><rect x="-75" y="-14" width="150" height="18" rx="8" fill="var(--rim)"/></g>')


CSS = """
:root{--wall:#ffd95e;--ink:#1f2a33;--shelf:#1c7c7d;--shelf2:#125556;--tin:#b9c3c9;--rib:#9aa6ad;--lit:#e4eaed;--rim:#83919a;--paper:#fff8e6;--red:#d8402f;--blue:#2456a6;--green:#2f7d4a;--sign:"Galindo",sans-serif;--label:"Outfit",sans-serif}
svg{position:absolute;inset:0}
.h{font-family:var(--sign);font-size:84px;fill:var(--ink)}.s{font-family:var(--label);font-size:32px;font-weight:600;fill:var(--ink)}.l{font-family:var(--label);font-size:32px;font-weight:800}
"""
TINS = (None, ('MIT', 'red', 'red'), None, None, ('Apache', 'blue', 'blue'), None, ('CC BY', 'green', 'green'))
assert TINS.count(None) == 4
body = f'''<svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="var(--wall)"/>
<rect y="560" width="1200" height="30" fill="var(--shelf)"/><rect y="590" width="1200" height="40" fill="var(--shelf2)"/>
{''.join(tin(i, t) for i, t in enumerate(TINS))}
<text class="h" x="50" y="130">No license on the label</text><text class="s" x="54" y="198">57% of Hugging Face models have no license tag</text></svg>'''

if __name__ == '__main__':
    render('tins', page(FONTS, CSS, body))
