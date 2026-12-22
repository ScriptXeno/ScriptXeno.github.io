# Cover for _posts/2027-01-27-catch-bad-csv-rows-nodejs-import.md: an egg-grading line.
# Each egg is an order record: candled on the belt, then packed (4,993 ready), held in a wire basket in pairs
# (O000001 at 11.37 and 14.11, O002700 twice) or cracked into the reject bin (2026-02-30 with 19.995, 2025-02-29, 1,2).
# Reference direction (2026-12-22, web search for vintage egg grading/candling posters: c.1964 Egg Marketing
# Board posters at the V&A, FSA candling photos): flat shapes, yolk yellow, pillar-box red, pulp grey.
# Direction only; every shape here is drawn for this post. Run from tools/covers: python cover_csv_eggs.py
from covers import page, render

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One'
         '&family=IBM+Plex+Mono:wght@500;700&family=Karla:wght@500;700&display=block">')


def cover():
    css = """
:root{--bg:oklch(38% .085 235);--belt:oklch(55% .2 28);--beltd:oklch(44% .17 28);--egg:oklch(95% .03 85);
 --eggd:oklch(84% .05 80);--yolk:oklch(84% .16 88);--ink:oklch(22% .03 250);--pulp:oklch(76% .02 80);
 --pulpd:oklch(64% .02 80);--wire:oklch(88% .02 250);--cream:oklch(97% .015 90);--mute:oklch(84% .04 235)}
body{background:var(--bg);color:var(--cream);font-family:Karla,sans-serif}
h1{position:absolute;left:56px;top:54px;width:470px;margin:0;font:400 66px/1.02 "Alfa Slab One";
 overflow-wrap:break-word;min-width:0}
h1 span{color:var(--yolk)}
.sub{position:absolute;left:58px;top:330px;width:440px;font:500 22px/1.4 Karla}
.by{position:absolute;left:58px;bottom:46px;font:500 16px "IBM Plex Mono";color:var(--mute)}
.belt{position:absolute;left:560px;top:214px;width:640px;height:30px;background:var(--belt);
 box-shadow:inset 0 -9px 0 var(--beltd)}
.roll{position:absolute;top:248px;width:26px;height:26px;border-radius:50%;background:var(--ink)}
.lamp{position:absolute;left:760px;top:34px;width:120px;height:62px;border-radius:60px 60px 8px 8px;background:var(--ink)}
.arm{position:absolute;left:814px;top:0;width:12px;height:36px;background:var(--ink)}
.beam{position:absolute;left:774px;top:96px;width:92px;height:116px;background:oklch(50% .07 225);
 clip-path:polygon(18% 0,82% 0,100% 100%,0 100%)}
.egg{position:absolute;width:62px;height:80px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:var(--egg);
 box-shadow:inset -8px -6px 0 var(--eggd);color:var(--ink);font:700 12px/1.1 Karla;letter-spacing:-.02em;
 display:flex;align-items:center;justify-content:center;text-align:center}
.egg i{font-style:normal;color:var(--belt)}
.egg.lit{background:var(--yolk);box-shadow:inset -8px -6px 0 oklch(76% .15 80)}
.carton{position:absolute;left:576px;top:404px;width:270px;height:124px;border-radius:8px 8px 18px 18px;background:var(--pulp);
 box-shadow:inset 0 -14px 0 var(--pulpd)}
.cup{position:absolute;top:388px;width:52px;height:40px;border-radius:50% 50% 8px 8px/70% 70% 8px 8px;background:var(--egg);
 box-shadow:inset -6px -4px 0 var(--eggd)}
.lab{position:absolute;font:700 17px "IBM Plex Mono";color:var(--ink)}
.big{position:absolute;font:400 40px "Alfa Slab One";color:var(--ink)}
.basket{position:absolute;left:880px;top:430px;width:150px;height:96px;border:5px solid var(--wire);border-top:none;
 border-radius:0 0 20px 20px;background:repeating-linear-gradient(90deg,transparent 0 16px,oklch(88% .02 250 / .7) 16px 19px)}
.bin{position:absolute;left:1050px;top:450px;width:136px;height:110px;background:var(--ink);border-radius:4px 4px 14px 14px}
.crack{position:absolute;width:56px;height:42px;background:var(--egg);box-shadow:inset -6px -4px 0 var(--eggd);
 clip-path:polygon(0 40%,14% 22%,26% 44%,40% 14%,54% 40%,68% 10%,82% 36%,100% 20%,100% 100%,0 100%);
 border-radius:0 0 50% 50%/0 0 80% 80%;color:var(--ink);font:700 12px Karla;display:flex;align-items:flex-end;
 justify-content:center;padding-bottom:6px;box-sizing:border-box}
.cap{position:absolute;top:578px;font:700 16px "IBM Plex Mono";color:var(--cream)}
"""
    body = """<h1>4,993 ready.<br>4 held.<br><span>3 rejected.</span></h1>
<div class="sub">QuietForge Labs checks a 5,000-order CSV export in Node.js, with no packages, before an importer gets near the database.</div>
<div class="by">Guest post by QuietForge Labs</div>
<div class="arm"></div><div class="lamp"></div><div class="beam"></div>
<div class="belt"></div>
<div class="roll" style="left:590px"></div><div class="roll" style="left:760px"></div><div class="roll" style="left:930px"></div><div class="roll" style="left:1100px"></div>
<div class="egg" style="left:600px;top:134px"><i>O</i>000006</div>
<div class="egg" style="left:690px;top:134px"><i>O</i>000005</div>
<div class="egg lit" style="left:789px;top:134px"><i>O</i>000004</div>
<div class="egg" style="left:890px;top:134px"><i>O</i>000001</div>
<div class="egg" style="left:980px;top:134px"><i>O</i>000002</div>
<div class="egg" style="left:1070px;top:134px"><i>O</i>000001</div>
<div class="cup" style="left:592px"></div><div class="cup" style="left:656px"></div><div class="cup" style="left:720px"></div><div class="cup" style="left:784px"></div>
<div class="carton"></div>
<div class="big" style="left:600px;top:440px">4,993</div>
<div class="lab" style="left:602px;top:494px">ready to import</div>
<div class="egg" style="left:892px;top:368px;transform:rotate(-8deg)">11.37</div>
<div class="egg" style="left:952px;top:372px;transform:rotate(7deg)">14.11</div>
<div class="egg" style="left:906px;top:430px;width:48px;height:62px;font-size:9px"><i>O</i>002700</div>
<div class="egg" style="left:962px;top:432px;width:48px;height:62px;font-size:9px"><i>O</i>002700</div>
<div class="basket"></div>
<div class="crack" style="left:1046px;top:400px;transform:rotate(-12deg)">02-30</div>
<div class="crack" style="left:1092px;top:392px">02-29</div>
<div class="crack" style="left:1138px;top:400px;transform:rotate(12deg)">1,2</div>
<div class="bin"></div>
<div class="cap" style="left:902px">4 held</div>
<div class="cap" style="left:1062px">3 rejected</div>"""
    return page(FONTS, css, body)


if __name__ == '__main__':
    render('catch-bad-csv-rows-nodejs-import', cover())
