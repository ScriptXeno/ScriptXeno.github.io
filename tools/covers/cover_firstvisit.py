# Cover for _posts/2027-01-03-test-first-visit-browser-storage.md: conceptual magazine cover, two storage jars.
# Reference direction (Dec 12 2026, Pinterest 'MIT Technology Review cover illustration minimal'): one flat
# conceptual image on a saturated field, heavy grotesk headline, almost no secondary text.
# Run from tools/covers: python cover_firstvisit.py  (writes out2/test-first-visit-browser-storage*.webp)
from covers import page, render

def firstvisit():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;800;900'
             '&family=JetBrains+Mono:wght@500;700&display=block">')
    css = """
:root{--paper:oklch(70% .19 18);--ink:oklch(17% .02 280);--cream:oklch(97% .015 80);--lid:oklch(30% .03 280);
 --task:oklch(86% .12 95);--blue:oklch(55% .15 255)}
body{background:var(--paper);color:var(--ink);font-family:"Archivo",sans-serif}
h1{position:absolute;left:60px;top:56px;width:520px;font:900 78px/.95 "Archivo";letter-spacing:-.035em}
h1 span{color:var(--cream)}
.sub{position:absolute;left:62px;top:396px;width:420px;font:500 22px/1.35 "Archivo"}
.by{position:absolute;left:62px;bottom:52px;font:500 16px "JetBrains Mono"}
.jar{position:absolute;bottom:0;width:250px;height:400px;background:var(--cream);border:6px solid var(--ink);border-bottom:0;
 border-radius:34px 34px 0 0}
.jar::before{content:"";position:absolute;left:24px;right:24px;top:-38px;height:32px;background:var(--lid);border:6px solid var(--ink);border-radius:10px}
.j1{left:610px}.j2{left:890px;background:transparent;border-style:dashed}
.j2::before{background:transparent;border-style:dashed}
.t{position:absolute;left:22px;right:22px;height:56px;background:var(--task);border:5px solid var(--ink);border-radius:8px;
 font:700 18px "JetBrains Mono";display:flex;align-items:center;padding-left:16px}
.lab{position:absolute;bottom:22px;left:0;right:0;text-align:center;font:800 22px "Archivo"}
.null{position:absolute;left:0;right:0;top:120px;text-align:center;font:700 54px "JetBrains Mono";color:var(--ink)}
.null small{display:block;margin-top:14px;font:500 16px/1.3 "JetBrains Mono"}
"""
    body = """<h1>The demo worked. <span>The first visit didn't.</span></h1>
<div class="sub">Test empty, returning and unreadable browser storage as separate cases, before a coding agent calls it done.</div>
<div class="by">Playwright lab · 5 isolated contexts</div>
<div class="jar j1"><div class="t" style="bottom:200px">Existing task</div>
<div class="t" style="bottom:120px">First task</div><div class="lab">demo profile</div></div>
<div class="jar j2"><div class="null">null<small>Cannot read<br>properties of null<br>(reading 'map')</small></div><div class="lab">first visit</div></div>"""
    return page(fonts, css, body)

if __name__ == '__main__':
    render('test-first-visit-browser-storage', firstvisit())
