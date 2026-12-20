# Cover for _posts/2027-01-17-building-133-browser-tools-solo-developer.md: a street vending machine whose
# slots hold ToolKnit's tools, every price tag "free"; the aim trainer (the most-used tool) is the one dropping
# into the tray. Reference direction (2026-12-20, flat Japanese vending machine posters and retro machine
# prints found by web search): flat colour blocks, a big glass window of coil rows, a keypad side panel.
# Direction only; every shape here is drawn for this post. Run from tools/covers: python cover_toolknit.py
from covers import page, render

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One'
         '&family=DM+Mono:wght@500&family=DM+Sans:wght@500;700&display=block">')

# Tool names from the article and toolknit.com; glyphs are plain text marks.
ROWS = [
    [('PDF to Word', 'P→W'), ('QR code', '▦'), ('JSON format', '{ }'), ('Merge PDF', '⧉')],
    [('Image compress', '◰'), ('Doc scanner', '⌗'), ('Word count', 'Aa'), ('Colour picker', '◐')],
    [('Base64', '64'), ('Video trim', '▷'), ('Audio cut', '♪'), ('Unit convert', '⇄')],
    [('Password', '✱'), ('OCR', 'T'), ('Markdown', 'M↓'), ('Aim trainer', '◎')],
]
PACK = ['var(--p1)', 'var(--p2)', 'var(--p3)', 'var(--p4)']


def coil(x, y, w=62):
    pts = ' '.join(f'{x + i * w / 10:.1f},{y + (5 if i % 2 else -5)}' for i in range(11))
    return f'<polyline points="{pts}" class="coil"/>'


def cover():
    css = """
:root{--bg:oklch(31% .055 205);--red:oklch(60% .19 27);--redd:oklch(47% .16 27);--glass:oklch(21% .03 235);
 --cream:oklch(96% .02 85);--ink:oklch(20% .02 250);--metal:oklch(78% .015 240);--lcd:oklch(84% .16 140);
 --p1:oklch(88% .11 95);--p2:oklch(82% .09 205);--p3:oklch(84% .1 340);--p4:oklch(86% .12 150)}
body{background:var(--bg);color:var(--cream);font-family:"DM Sans",sans-serif}
h1{position:absolute;left:58px;top:70px;width:540px;margin:0;font:400 56px/1.08 "Dela Gothic One";letter-spacing:-.01em;
 overflow-wrap:break-word;min-width:0}
h1 em{font-style:normal;color:var(--p1)}
.sub{position:absolute;left:60px;top:348px;width:480px;font:500 23px/1.38 "DM Sans"}
.by{position:absolute;left:60px;bottom:50px;font:500 17px "DM Mono";color:var(--p2)}
.m{position:absolute;left:624px;top:34px;width:536px;height:640px;background:var(--red);border-radius:30px 30px 0 0;
 box-shadow:inset -18px 0 0 var(--redd)}
.top{position:absolute;left:660px;top:52px;width:330px;height:30px;font:400 22px "Dela Gothic One";color:var(--cream)}
.win{position:absolute;left:656px;top:90px;width:340px;height:446px;background:var(--glass);border-radius:14px;
 border:6px solid var(--ink)}
.slot{position:absolute;width:74px;height:72px;border-radius:7px 7px 3px 3px;color:var(--ink);text-align:center}
.slot b{display:block;margin-top:9px;font:700 21px "DM Mono"}
.slot i{display:block;margin-top:4px;font:700 10.5px/1.1 "DM Sans";font-style:normal;padding:0 3px}
.tag{position:absolute;width:40px;height:17px;border-radius:3px;background:var(--cream);color:var(--ink);
 font:500 11px/17px "DM Mono";text-align:center}
svg.c{position:absolute;inset:0}
.coil{fill:none;stroke:var(--metal);stroke-width:3;stroke-linejoin:round}
.side{position:absolute;left:1010px;top:90px;width:118px}
.lcd{height:44px;border-radius:6px;background:var(--ink);color:var(--lcd);font:500 24px/44px "DM Mono";text-align:center}
.keys{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;margin-top:14px}
.keys span{height:30px;border-radius:5px;background:var(--cream);color:var(--ink);font:500 15px/30px "DM Mono";text-align:center}
.keys span.on{background:var(--p1)}
.coin{margin:22px auto 0;width:16px;height:52px;border-radius:8px;background:var(--ink);border:4px solid var(--metal)}
.coinl{margin-top:8px;text-align:center;font:500 13px "DM Mono";color:var(--cream)}
.tray{position:absolute;left:676px;top:556px;width:300px;height:60px;border-radius:10px;background:var(--ink)}
.drop{position:absolute;left:770px;top:548px;width:96px;height:58px;border-radius:7px;background:var(--p4);color:var(--ink);
 transform:rotate(-11deg);text-align:center}
.drop b{display:block;margin-top:5px;font:700 24px "DM Mono"}
.drop i{display:block;font:700 12px "DM Sans";font-style:normal}
"""
    slots, tags, coils = [], [], []
    for r, row in enumerate(ROWS):
        y = 106 + r * 108
        for c, (name, glyph) in enumerate(row):
            x = 668 + c * 82
            if (name, glyph) == ('Aim trainer', '◎'):  # its slot is empty: it is the one dropping
                coils.append(coil(x + 6, y + 86))
                tags.append(f'<div class="tag" style="left:{x+17}px;top:{y+93}px">free</div>')
                continue
            slots.append(f'<div class="slot" style="left:{x}px;top:{y}px;background:{PACK[(r+c)%4]}"><b>{glyph}</b><i>{name}</i></div>')
            coils.append(coil(x + 6, y + 86))
            tags.append(f'<div class="tag" style="left:{x+17}px;top:{y+93}px">free</div>')
    keys = ''.join(f'<span{" class=on" if k in ("D","4") else ""}>{k}</span>' for k in 'ABCD1234567890'[:12])
    body = f"""<h1>133 tools.<br>One developer.<br><em>Zero uploads.</em></h1>
<div class="sub">What Henry learned building ToolKnit at night: an aim trainer beat the PDF tools, and the site runs on $140 a month.</div>
<div class="by">Guest post by Henry, ToolKnit</div>
<div class="m"></div><div class="top">ToolKnit</div>
<div class="win"></div>
<svg class="c" viewBox="0 0 1200 630">{''.join(coils)}</svg>
{''.join(slots)}{''.join(tags)}
<div class="side"><div class="lcd">D4</div><div class="keys">{keys}</div><div class="coin"></div><div class="coinl">0 coins</div></div>
<div class="tray"></div>
<div class="drop"><b>◎</b><i>Aim trainer</i></div>"""
    return page(FONTS, css, body)


if __name__ == '__main__':
    render('building-133-browser-tools-solo-developer', cover())
