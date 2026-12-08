# Cover for 2026-12-30-best-email-client-for-linux: a printed periodic-table wall chart of Linux mail clients.
# Material: classroom wall chart (flat group colours, ruled tiles, legend key). Versions and dates from the post,
# checked December 8, 2026. Marks: Simple Icons 16.39.0 (CC0). Run from tools/covers: python cover_linuxmail.py
from covers import svg, page, render

def linuxmail():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@600;700'
             '&family=Instrument+Sans:wght@400;500;600&family=DM+Mono:wght@400;500&display=block">')
    css = """
:root{--paper:oklch(96% .012 100);--ink:oklch(20% .02 250);--muted:oklch(44% .02 250);--rule:oklch(80% .015 100);
 --any:oklch(88% .075 85);--gnome:oklch(87% .055 245);--kde:oklch(87% .06 185);--tty:oklch(86% .012 250);--hot:oklch(62% .19 42);
 --display:"Sora",sans-serif;--body:"Instrument Sans",system-ui,sans-serif;--mono:"DM Mono",monospace}
body{color:var(--ink);font-family:var(--body)}
.left{position:absolute;left:56px;top:54px;width:450px;bottom:50px}
.kick{font:500 17px var(--body);color:var(--muted)}
h1{font:700 64px/1.0 var(--display);letter-spacing:-.03em;margin-top:14px}
.sub{font:400 20px/1.42 var(--body);margin-top:20px;width:430px}
.ub{margin-top:22px;display:flex;align-items:center;gap:12px;font:500 16px/1.35 var(--body);border-left:4px solid var(--hot);padding-left:12px}
.marks{position:absolute;left:0;bottom:0;width:450px;padding-top:14px;border-top:2px solid var(--ink)}
.marks .row{display:flex;align-items:center;gap:22px}
.marks small{display:block;font:400 14px var(--body);color:var(--muted);margin-top:10px}
.chart{position:absolute;left:560px;top:54px;width:588px}
.chart h3{display:flex;justify-content:space-between;align-items:baseline;font:600 17px var(--body);padding-bottom:8px;border-bottom:2px solid var(--ink);margin-bottom:10px}
.chart h3 span{font:400 14px var(--mono);color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
.el{height:150px;border:1.5px solid var(--ink);padding:9px 10px;display:flex;flex-direction:column;position:relative}
.el .t{display:flex;justify-content:space-between;font:500 13px var(--mono)}
.el b{font:700 50px/1 var(--display);letter-spacing:-.03em;margin-top:14px}
.el .n{font:600 14.5px var(--body);margin-top:auto}
.el .v{font:400 12.5px var(--mono);color:var(--muted)}
.el.any{background:var(--any)}.el.gnome{background:var(--gnome)}.el.kde{background:var(--kde)}.el.tty{background:var(--tty)}
.el.hot{background:var(--ink);color:var(--paper);outline:4px solid var(--hot);outline-offset:3px}
.el.hot .v{color:var(--paper)}
.key{display:flex;gap:18px;margin-top:16px;font:500 14px var(--body)}
.key span{display:flex;align-items:center;gap:7px}
.key i{width:16px;height:16px;border:1.5px solid var(--ink);display:inline-block}
.foot{position:absolute;left:560px;bottom:50px;width:588px;font:400 14.5px/1.4 var(--body);color:var(--muted);border-top:1px solid var(--rule);padding-top:10px}
.foot b{color:var(--ink);font-weight:600}
"""
    els = [('Tb', 'Thunderbird', '161.0', 'any hot'), ('Bb', 'Betterbird', '153.8.0esr', 'any'),
           ('Ev', 'Evolution', '3.62.2', 'gnome'), ('Gy', 'Geary', '46.0', 'gnome'), ('Km', 'KMail', '6.8.3', 'kde'),
           ('Cm', 'Claws Mail', '4.4.1', 'any'), ('Ms', 'Mailspring', '1.26.2', 'any'),
           ('Ae', 'aerc', '0.22.1', 'tty'), ('Nm', 'NeoMutt', '20260616', 'tty'), ('Al', 'Alpine', '2.26', 'tty')]
    grid = ''.join(f'<div class="el {c}"><div class="t"><span>{i + 1}</span></div><b>{s}</b><span class="n">{n}</span><span class="v">{v}</span></div>'
                   for i, (s, n, v, c) in enumerate(els))
    key = ''.join(f'<span><i style="background:var(--{k})"></i>{t}</span>' for k, t in
                  (('any', 'Any desktop'), ('gnome', 'GNOME'), ('kde', 'KDE Plasma'), ('tty', 'Terminal')))
    marks = ''.join(svg(m, 30, 'var(--ink)') for m in ('linux', 'ubuntu', 'debian', 'fedora', 'linuxmint', 'archlinux', 'flathub'))
    body = f'''<div class="left"><div class="kick">A Linux desk reference, December 2026</div>
<h1>Best email client for Linux</h1>
<div class="sub">Ten clients for GNOME, KDE and the terminal, with apt, dnf and Flatpak installs.</div>
<div class="ub">{svg("ubuntu", 26, "var(--hot)")}Ubuntu 26.04 adds Thunderbird only with the Extended selection.</div>
<div class="marks"><div class="row">{marks}</div><small>Packages and Flathub IDs checked on 8 December 2026</small></div></div>
<div class="chart"><h3>Latest release<span>8 Dec 2026</span></h3><div class="grid">{grid}</div><div class="key">{key}</div></div>
<div class="foot"><b>EWS off, 1 Apr 2027.</b> Microsoft 365 users need Graph or IMAP: Thunderbird 154+, Evolution's Microsoft 365 backend.</div>'''
    return page(fonts, css, body)

if __name__ == '__main__':
    render('best-email-client-for-linux', linuxmail())
