# Cover for _posts/2027-01-19-npm-vs-pypi-every-package.md: a flat iceberg. The small tip above the waterline is the
# top 15,000 that most studies measure; the mass below is every live npm package and PyPI project, carrying two of the
# post's gaps (npm single maintainer 46% -> 85%, npm provenance 37% -> 7%).
# Reference direction (2026-12-22, web search for Swiss-style minimalist posters: flat unshaded shapes on solid fields,
# asymmetric blocks). Direction only; drawn for this post. Run from tools/covers: python cover_iceberg.py
from covers import page, render

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black'
         '&family=Archivo:wght@500;700&family=JetBrains+Mono:wght@500;700&display=block">')


def cover():
    css = """
:root{--sky:oklch(93% .03 220);--sea:oklch(30% .07 250);--seal:oklch(36% .075 250);--ice:oklch(98% .01 220);
 --iced:oklch(86% .045 225);--deep:oklch(72% .07 230);--ink:oklch(20% .04 255);--sun:oklch(84% .16 85);--mute:oklch(78% .05 240)}
body{background:var(--sea);color:var(--ice);font-family:Archivo,sans-serif}
.sky{position:absolute;left:0;top:0;width:1200px;height:200px;background:var(--sky)}
.sun{position:absolute;left:1046px;top:40px;width:84px;height:84px;border-radius:50%;background:var(--sun)}
h1{position:absolute;left:56px;top:34px;width:640px;margin:0;font:400 64px/1.0 "Archivo Black";color:var(--ink);
 overflow-wrap:break-word;min-width:0}
.sub{position:absolute;left:58px;top:250px;width:420px;font:500 23px/1.4 Archivo;color:var(--ice)}
.by{position:absolute;left:58px;bottom:44px;font:500 16px "JetBrains Mono";color:var(--mute)}
.tip{position:absolute;left:770px;top:118px;width:150px;height:82px;background:var(--ice);clip-path:polygon(42% 0,100% 100%,0 100%)}
.tipl{position:absolute;left:930px;top:150px;font:700 20px "JetBrains Mono";color:var(--ink)}
.berg{position:absolute;left:560px;top:200px;width:600px;height:430px;background:var(--deep);
 clip-path:polygon(32% 0,59% 0,78% 14%,100% 46%,92% 78%,70% 100%,14% 100%,0 70%,8% 30%)}
.line{position:absolute;left:0;top:198px;width:1200px;height:4px;background:var(--ice)}
.big{position:absolute;left:676px;top:262px;font:400 44px/1.05 "Archivo Black";color:var(--ink)}
.small{position:absolute;left:678px;top:364px;font:700 18px "JetBrains Mono";color:var(--ink)}
.stat{position:absolute;left:678px;width:400px;font:500 19px/1.3 Archivo;color:var(--ink)}
.stat b{font:400 34px "Archivo Black";margin-right:8px}
.stat i{font-style:normal;font:700 16px "JetBrains Mono";opacity:.75}
"""
    body = """<div class="sky"></div><div class="sun"></div>
<h1>Below the top 15,000</h1>
<div class="sub">We measured every npm package and every PyPI project. The registry under the popular list looks nothing like it.</div>
<div class="by">ScriptXeno registry census, December 2026</div>
<div class="berg"></div>
<div class="tip"></div><div class="tipl">top 15,000</div>
<div class="line"></div>
<div class="big">4.7 million npm<br>930,747 PyPI</div>
<div class="small">every live package, 14 Dec 2026</div>
<div class="stat" style="top:410px"><b>85%</b>one npm maintainer<br><i>46% in the top 15,000</i></div>
<div class="stat" style="top:490px"><b>7%</b>npm provenance<br><i>37% in the top 15,000</i></div>"""
    return page(FONTS, css, body)


if __name__ == '__main__':
    render('npm-vs-pypi-every-package', cover())
