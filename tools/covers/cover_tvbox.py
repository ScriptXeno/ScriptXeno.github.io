# Cover for _posts/2027-01-15-rk3318-tv-box-armbian-home-server.md: hardware-store blister pack on a peg hook.
# Reference direction (Dec 18 2026, retail blister card guides and vintage packaging roundups: stiff printed
# backing card, hang hole at the top, thermoformed bubble, starburst sticker): the owner's real RK3318 board
# photo sealed in the bubble, every line on the card taken from the post. Only mark: Debian.
# Run from tools/covers: python cover_tvbox.py  (writes out2/rk3318-tv-box-armbian-home-server*.webp)
import os
from covers import page, render, svg, HERE

def tvbox():
    board = 'file:///' + os.path.join(HERE, 'icons', 'rk3318-board.png').replace('\\', '/')
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800;900'
             '&family=Archivo:wght@500;700&display=block">')
    css = """
:root{--paper:oklch(42% .07 200);--wall2:oklch(38% .07 200);--card:oklch(95% .03 90);--red:oklch(55% .2 28);
 --ink:oklch(20% .02 260);--sun:oklch(86% .16 92);--back:oklch(88% .04 90);--chrome:oklch(80% .01 250);--chrome2:oklch(58% .01 250)}
body{background:repeating-linear-gradient(90deg,var(--paper) 0 118px,var(--wall2) 118px 122px);font-family:Archivo,sans-serif}
.tab{position:absolute;left:520px;top:22px;width:160px;height:70px;background:var(--card);border-radius:14px 14px 0 0}
.slot{position:absolute;left:574px;top:36px;width:52px;height:20px;border-radius:10px;background:var(--wall2)}
.hook{position:absolute;left:589px;top:0;width:22px;height:52px;background:var(--chrome);border-right:6px solid var(--chrome2);border-radius:0 0 11px 11px;z-index:2}
.card{position:absolute;left:60px;top:90px;width:1080px;height:510px;background:var(--card);box-shadow:0 10px 0 oklch(0% 0 0/.22)}
.band{position:absolute;left:0;top:0;width:560px;height:250px;background:var(--red)}
h1{position:absolute;left:44px;top:30px;width:500px;font:900 84px/.9 "Big Shoulders Display";color:var(--card)}
.sub{position:absolute;left:46px;top:268px;width:480px;font:700 23px/1.3 Archivo;color:var(--ink)}
ul{position:absolute;left:46px;top:345px;list-style:none;font:500 18px/1.55 Archivo;color:var(--ink)}
ul li::before{content:"";display:inline-block;width:10px;height:10px;background:var(--red);margin-right:10px}
.warn{position:absolute;left:0;bottom:0;width:560px;height:46px;background:var(--ink);color:var(--sun);
 font:700 18px/46px Archivo;padding-left:46px}
.bubble{position:absolute;left:600px;top:26px;width:440px;height:458px;border-radius:38px;background:var(--back);
 border:3px solid oklch(100% 0 0/.85);box-shadow:inset 0 0 0 10px oklch(100% 0 0/.35)}
.bubble img{position:absolute;left:50%;top:50%;height:410px;transform:translate(-50%,-50%) rotate(-2deg)}
.shine{position:absolute;left:628px;top:50px;width:16px;height:300px;border-radius:8px;background:oklch(100% 0 0/.55)}
.shine2{position:absolute;left:654px;top:60px;width:6px;height:150px;border-radius:3px;background:oklch(100% 0 0/.45)}
.burst{position:absolute;left:955px;top:-40px;width:150px;height:150px;background:var(--sun);color:var(--ink);
 clip-path:polygon(50% 0,61% 15%,79% 9%,80% 28%,98% 33%,88% 50%,98% 67%,80% 72%,79% 91%,61% 85%,50% 100%,39% 85%,21% 91%,20% 72%,2% 67%,12% 50%,2% 33%,20% 28%,21% 9%,39% 15%);
 display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;transform:rotate(-10deg)}
.burst b{font:900 34px/.9 "Big Shoulders Display"}.burst span{font:700 14px/1.2 Archivo}
.mark{position:absolute;left:478px;top:180px}
"""
    body = f"""<div class="hook"></div><div class="tab"></div><div class="slot"></div>
<div class="card"><div class="band"></div>
<h1>TV box to Linux server</h1>
<div class="sub">H96 Max, RK3318. Android out, Armbian in. 4 GB and 32 GB, checked in Linux.</div>
<ul><li>Multitool on an 8 GB microSD</li><li>Debian 13 minimal, kernel 6.18.68</li><li>62 to 65 °C at 1.1 GHz, no fan</li></ul>
<div class="warn">5 V only, centre positive. Never the 19 V laptop charger.</div>
<div class="bubble"><img src="{board}" alt=""></div><div class="shine"></div><div class="shine2"></div>
<div class="burst"><b>Armbian</b><span>26.11 rolling</span></div>
<div class="mark">{svg('debian', 44, 'var(--card)')}</div></div>"""
    return page(fonts, css, body)

if __name__ == '__main__':
    render('rk3318-tv-box-armbian-home-server', tvbox())
