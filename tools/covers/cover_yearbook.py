# Cover for the "how many GitHub pull requests are written by AI" post: a school yearbook page of 20 portraits where the
# robots are in the measured share. BOTS holds their seats; keep its length at round(share * 20).
# Reference direction (2026-12-23): 1970s American yearbook portrait pages; direction only, drawn for this post, no real people.
# Run from tools/covers: python cover_yearbook.py, then fussybowerbird check out2/yearbook.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rokkitt:wght@500;700;900&display=block">'
BOTS = {1, 3, 7, 10, 14, 18}
SKIN = ['#f0c9a4', '#c98d5f', '#8a5a3c', '#e5b088', '#5f3d2b']
HAIR = ['#2c2320', '#6b3f22', '#c08a3e', '#1f2430', '#8d3b22']
TOP = ['#2f6f73', '#b5532f', '#3b4a7a', '#d9a441', '#6d2f45']
W, H = 104, 122


def person(k):
    s, h, t = SKIN[(k*3+1) % 5], HAIR[(k*2) % 5], TOP[(k*3+k//5) % 5]
    v = (k*5 + k//4) % 6
    back = {0: f'<path d="M26 98V48a26 28 0 0 1 52 0V98z" fill="{h}"/>', 1: f'<circle cx="52" cy="42" r="35" fill="{h}"/>',
            4: f'<path d="M24 80c-6-56 62-56 56 0z" fill="{h}"/>'}.get(v, '')
    front = {0: f'<path d="M31 50c2-22 34-26 42 0c-14-2-26-6-30-12c-2 6-6 10-12 12z" fill="{h}"/>',
             1: f'<path d="M33 44c4-16 34-16 38 0c-12-6-26-6-38 0z" fill="{h}"/>',
             2: f'<path d="M31 50V38c4-22 38-22 42 0v12c-4-8-6-12-8-14H40c-4 4-6 8-9 14z" fill="{h}"/>',
             3: f'<path d="M30 48c-4-30 46-36 45-4c-10 0-24-2-32-10c-2 8-8 10-13 14z" fill="{h}"/>',
             4: f'<path d="M31 52c0-28 42-28 42 0c-6-10-14-14-21-14s-15 4-21 14z" fill="{h}"/>',
             5: f'<path d="M31 46c0-24 42-24 42 0z" fill="{h}"/><circle cx="52" cy="18" r="10" fill="{h}"/>'}[v]
    spec = '<g fill="none" stroke="#2a1d1d" stroke-width="2.6"><circle cx="43.500" cy="55" r="7"/><circle cx="60.500" cy="55" r="7"/><path d="M50.500 55h3"/></g>' if k % 4 == 1 else ''
    return (back + f'<path d="M12 {H}c0-26 18-34 40-34s40 8 40 34z" fill="{t}"/><path d="M43 74h18v14c-4 8-14 8-18 0z" fill="{s}"/>'
            f'<path d="M31 50c0-28 42-28 42 0v8c0 30-42 30-42 0z" fill="{s}"/>{front}{spec}'
            '<circle cx="43.500" cy="55" r="2.600" fill="#2a1d1d"/><circle cx="60.500" cy="55" r="2.600" fill="#2a1d1d"/>'
            '<path d="M45 67q7 6 14 0" fill="none" stroke="#2a1d1d" stroke-width="2.600" stroke-linecap="round"/>')


def robot(k):
    return (f'<path d="M14 {H}V104q0-12 12-12h52q12 0 12 12v18z" fill="var(--steel)"/><path d="M44 78h16v16h-16z" fill="var(--steel2)"/>'
            '<path d="M52 24V12" stroke="var(--steel2)" stroke-width="5"/><circle cx="52" cy="11" r="6" fill="var(--red)"/>'
            '<rect x="20" y="42" width="64" height="16" rx="5" fill="var(--steel2)"/><rect x="26" y="24" width="52" height="56" rx="10" fill="var(--steel)"/>'
            '<rect x="33" y="35" width="38" height="20" rx="8" fill="var(--ink)"/><circle cx="43" cy="45" r="5" fill="var(--glow)"/><circle cx="61" cy="45" r="5" fill="var(--glow)"/>'
            '<path d="M40 66h24M46 62v8M52 62v8M58 62v8" stroke="var(--ink)" stroke-width="3" stroke-linecap="round"/>'
            '<path d="M42 96l10 7l10-7v14l-10-7l-10 7z" fill="var(--red)"/>')


def cover(sub, by):
    css = """
:root{--page:#f3e7cf;--ink:#3a1420;--maroon:#7a1f36;--bg1:#a9c0b6;--bg2:#dcb98a;--botbg:#f6d04d;--steel:#c9d2d6;--steel2:#8f9ba3;--red:#d63c2f;--glow:#9ff0e0}
body{background:var(--page);color:var(--ink);font-family:"Rokkitt",serif}
svg.art{position:absolute;inset:0}
h1{position:absolute;left:56px;top:48px;width:460px;margin:0;font:900 116px/.86 "Rokkitt";letter-spacing:-.02em;color:var(--maroon);overflow-wrap:break-word;min-width:0}
.sub{position:absolute;left:58px;top:374px;width:430px;font:700 34px/1.14 "Rokkitt"}
.by{position:absolute;left:58px;bottom:46px;font:500 24px "Rokkitt"}
"""
    g = ''
    for k in range(20):
        x, y = 560 + (k % 5)*118, 44 + (k // 5)*138
        bot = k in BOTS
        bg = 'var(--botbg)' if bot else ('var(--bg1)' if (k + k//5) % 2 else 'var(--bg2)')
        g += (f'<g transform="translate({x} {y})"><clipPath id="c{k}"><rect width="{W}" height="{H}"/></clipPath><rect x="-4" y="-4" width="{W+8}" height="{H+8}" fill="#fffaf0"/>'
              f'<g clip-path="url(#c{k})"><rect width="{W}" height="{H}" fill="{bg}"/>{robot(k) if bot else person(k)}</g></g>')
    return page(FONTS, css, f'<svg class="art" width="1200" height="630" viewBox="0 0 1200 630">{g}</svg><h1>GitHub, class of 2026</h1><div class="sub">{sub}</div><div class="by">{by}</div>')


if __name__ == '__main__':
    render('yearbook', cover("Almost three in ten public pull requests carry an AI agent's mark", 'ScriptXeno, original data'))
