# Cover for 2026-12-26-best-free-email-clients: airmail envelope with a postage rate card.
# Material: airmail stationery (striped edge, perforated stamps, ink postmark). Figures from the post,
# checked December 8, 2026. Marks: Simple Icons 16.39.0 (CC0). Run from tools/covers: python cover_freeemail.py
from covers import svg, page, render

def freeemail():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,500'
             '&family=Work+Sans:wght@400;500;600&family=Space+Mono:wght@400;700&display=block">')
    css = """
:root{--paper:oklch(95% .022 86);--card:oklch(98.5% .008 90);--ink:oklch(22% .04 262);--muted:oklch(45% .03 262);
 --rule:oklch(82% .02 85);--red:oklch(55% .19 27);--blue:oklch(42% .14 262);
 --display:"Fraunces",Georgia,serif;--body:"Work Sans",system-ui,sans-serif;--mono:"Space Mono",monospace}
body{color:var(--ink);font-family:var(--body)}
.edge{position:absolute;inset:0;background:repeating-linear-gradient(135deg,var(--red) 0 26px,var(--paper) 26px 40px,var(--blue) 40px 66px,var(--paper) 66px 80px)}
.env{position:absolute;inset:18px;background:var(--paper)}
.from{position:absolute;left:62px;top:56px;font:500 18px/1.4 var(--body);color:var(--muted)}
h1{position:absolute;left:58px;top:104px;width:560px;font:600 80px/.92 var(--display);font-variation-settings:"opsz" 144;letter-spacing:-.025em}
h1 i{display:block;font-style:italic;font-weight:500;font-size:50px;letter-spacing:-.01em;color:var(--red);margin-top:10px}
.sub{position:absolute;left:62px;top:300px;width:520px;font:400 21px/1.45 var(--body)}
.stamps{position:absolute;left:62px;bottom:58px;display:flex;gap:14px}
.st{width:74px;height:86px;background:var(--card);border:5px dotted var(--paper);outline:1.5px solid var(--rule);outline-offset:-9px;
 display:flex;align-items:center;justify-content:center}
.card{position:absolute;left:640px;top:58px;width:500px;background:var(--card);border:1.5px solid var(--ink);padding:18px 24px 10px}
.card h3{display:flex;justify-content:space-between;align-items:baseline;font:600 20px var(--display);padding-bottom:10px;border-bottom:2px solid var(--ink)}
.card h3 span{font:400 15px var(--body);color:var(--muted)}
.r{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;height:64px;border-bottom:1px solid var(--rule)}
.r:last-child{border-bottom:0}
.r b{display:block;font:600 22px var(--body)}.r small{display:block;font:400 15px var(--body);color:var(--muted);margin-top:2px}
.r .p{font:700 30px/1 var(--mono);text-align:right}
.r .p em{font:400 14px/1.2 var(--mono);margin-top:3px;font-style:normal;color:var(--muted);display:block}
.r.ad .p{color:var(--red)}
.pm{position:absolute;left:604px;top:432px;width:176px;height:176px;border-radius:50%;border:3px solid var(--blue);color:var(--blue);
 transform:rotate(-14deg);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;mix-blend-mode:multiply;opacity:.85}
.pm::before{content:"";position:absolute;inset:8px;border-radius:50%;border:1.5px solid var(--blue)}
.pm small{font:400 13px/1.3 var(--mono)}.pm b{font:700 25px/1.15 var(--mono);margin:4px 0}
.cancel{position:absolute;left:768px;top:500px;width:210px;height:44px;transform:rotate(-14deg);mix-blend-mode:multiply;opacity:.7}
"""
    rows = [('Thunderbird', 'Windows, macOS, Linux; no paid tier', '$0', '', ''),
            ('Betterbird', 'Thunderbird ESR, tuned', '$0', '', ''),
            ('Mailspring', 'Pro adds receipts, tracking', '$0', 'Pro $8/mo', ''),
            ('eM Client', '2 accounts, 1 device, home use', '$0', '', ''),
            ('New Outlook', 'Free personal accounts', '$0', 'with ads', 'ad')]
    rs = ''.join(f'<div class="r {c}"><div><b>{n}</b><small>{d}</small></div><span class="p">{p}<em>{e}</em></span></div>' for n, d, p, e, c in rows)
    marks = ['thunderbird', 'gnome', 'kde', 'apple', 'linux', 'gnuprivacyguard']
    stamps = ''.join(f'<div class="st">{svg(m, 34, "var(--ink)")}</div>' for m in marks)
    wave = ''.join(f'<path d="M0 {y} q 17.5 -7 35 0 t 35 0 t 35 0 t 35 0 t 35 0 t 35 0" fill="none" stroke="var(--blue)" stroke-width="2.5"/>' for y in (8, 22, 36))
    body = f'''<div class="edge"></div><div class="env"></div>
<div class="from">Rate card, checked December 8, 2026</div>
<h1>Free email clients<i>open source first</i></h1>
<div class="sub">For Windows 11, macOS and Linux, with each free limit and license checked at the source.</div>
<div class="stamps">{stamps}</div>
<div class="card"><h3>What free gets you<span>price, Dec 2026</span></h3>{rs}</div>
<div class="pm"><small>Exchange Online</small><b>EWS OFF</b><small>1 APR 2027</small></div>
<svg class="cancel" viewBox="0 0 210 44">{wave}</svg>'''
    return page(fonts, css, body)

if __name__ == '__main__':
    render('best-free-email-clients', freeemail())
