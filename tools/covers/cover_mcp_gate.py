# Cover for _posts/2027-01-21-mcp-client-validation-count-tool-calls.md: a two-lane station ticket barrier.
# The incomplete call {"a": 2} is stopped at a closed red-X gate; the complete call {"a": 2, "b": 3} passes an
# open green-arrow gate; a mechanical counter over the barrier reads 0001 tools/call sent.
# Reference direction (2026-12-20, web search for flat flap-barrier and turnstile illustrations, e.g. stock
# "flap barrier with indicator lights" sets): flat cabinets, status lights, floor lane markings.
# Direction only; every shape here is drawn for this post. Run from tools/covers: python cover_mcp_gate.py
from covers import page, render

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@800'
         '&family=Space+Mono:wght@400;700&family=Instrument+Sans:wght@500;600&display=block">')


def cover():
    css = """
:root{--bg:oklch(29% .075 330);--floor:oklch(36% .07 330);--steel:oklch(86% .012 260);--steeld:oklch(66% .015 260);
 --ink:oklch(19% .03 300);--cream:oklch(96% .02 85);--tix:oklch(88% .13 88);--red:oklch(63% .21 27);
 --green:oklch(76% .18 150);--lane:oklch(83% .14 88);--mute:oklch(80% .05 330)}
body{background:var(--bg);color:var(--cream);font-family:"Instrument Sans",sans-serif}
h1{position:absolute;left:58px;top:58px;width:540px;margin:0;font:800 82px/.95 "Big Shoulders Display";
 overflow-wrap:break-word;min-width:0}
h1 span{color:var(--tix)}
.sub{position:absolute;left:60px;top:368px;width:470px;font:500 22px/1.4 "Instrument Sans";color:var(--cream)}
.by{position:absolute;left:60px;bottom:48px;font:400 16px "Space Mono";color:var(--mute)}
.floor{position:absolute;left:600px;top:470px;width:600px;height:160px;background:var(--floor)}
.rod{position:absolute;top:160px;width:8px;height:110px;background:var(--steeld)}
.beam{position:absolute;left:628px;top:64px;width:548px;height:96px;border-radius:12px;background:var(--ink)}
.blab{position:absolute;left:652px;top:78px;font:600 17px "Instrument Sans";color:var(--mute)}
.odo{position:absolute;left:652px;top:104px;display:flex;gap:6px}
.odo b{width:42px;height:46px;border-radius:5px;background:var(--cream);color:var(--ink);font:700 34px/46px "Space Mono";
 text-align:center;box-shadow:inset 0 -6px 0 oklch(85% .02 85)}
.odo b.hot{background:var(--tix)}
.cnote{position:absolute;left:900px;top:84px;width:250px;font:400 14px/1.45 "Space Mono";color:var(--mute)}
.cab{position:absolute;top:262px;width:56px;height:220px;border-radius:10px 10px 4px 4px;background:var(--steel);
 box-shadow:inset -10px 0 0 var(--steeld)}
.light{position:absolute;top:274px;width:46px;height:46px;border-radius:50%;background:var(--ink);
 font:700 30px/46px "Space Mono";text-align:center}
.flap{position:absolute;top:352px;height:26px;border-radius:13px}
.flapo{position:absolute;top:330px;width:18px;height:70px;border-radius:9px;background:var(--green)}
.tk{position:absolute;width:190px;height:86px;border-radius:8px;background:var(--tix);color:var(--ink);padding:12px 16px;
 box-sizing:border-box}
.tk::before{content:"";position:absolute;left:88%;top:0;bottom:0;border-left:2px dashed oklch(55% .08 80)}
.tk i{display:block;font:500 13px "Instrument Sans";font-style:normal}
.tk b{display:block;margin-top:5px;font:700 18px "Space Mono";white-space:nowrap}
.stamp{position:absolute;padding:4px 10px;border:3px solid var(--red);border-radius:6px;color:var(--red);
 font:700 15px "Space Mono";background:oklch(88% .13 88 / .85)}
.res{position:absolute;font:700 22px "Space Mono";color:var(--green)}
"""
    body = """<h1>Blocked at<br>the gate.<br><span>Zero calls sent.</span></h1>
<div class="sub">Viorel counts tools/call where it leaves the MCP client, so a missing argument shows up as nothing sent, not just another error.</div>
<div class="by">Guest post by Viorel Ciprian Brisc</div>
<div class="floor"></div>
<div class="rod" style="left:664px"></div><div class="rod" style="left:1144px"></div>
<div class="beam"></div>
<div class="blab">tools/call sent</div>
<div class="odo"><b>0</b><b>0</b><b>0</b><b class="hot">1</b></div>
<div class="cnote">after {"a": 2}: 0000<br>after {"a": 2, "b": 3}: 0001</div>
<div class="cab" style="left:640px"></div><div class="cab" style="left:880px"></div><div class="cab" style="left:1120px"></div>
<div class="light" style="left:645px;color:var(--red)">&times;</div>
<div class="light" style="left:885px;color:var(--green)">&rarr;</div>
<div class="flap" style="left:696px;width:86px;background:var(--red)"></div>
<div class="flap" style="left:794px;width:86px;background:var(--red)"></div>
<div class="flapo" style="left:937px"></div><div class="flapo" style="left:1101px"></div>
<div class="tk" style="left:944px;top:372px;width:172px;height:80px;transform:rotate(3deg)"><i>tools/call add</i><b>{"a":2,"b":3}</b></div>
<div class="res" style="left:1012px;top:464px">= 5</div>
<div class="tk" style="left:672px;top:492px;transform:rotate(-7deg)"><i>tools/call add</i><b>{"a": 2}</b></div>
<div class="stamp" style="left:706px;top:548px;transform:rotate(-10deg)">'b' is required</div>"""
    return page(FONTS, css, body)


if __name__ == '__main__':
    render('mcp-client-validation-count-tool-calls', cover())
