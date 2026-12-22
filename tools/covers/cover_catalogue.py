# Cover for _posts/2027-01-09-fussybowerbird-blog-covers-coding-agent.md: a library card-catalogue drawer. Each card is
# an object an earlier cover used; the front card (universal travel adapter, from the wiki's real run) is stamped
# "already used", which is what `fussybowerbird used` / the repeat rule do.
# Reference direction (2026-12-22, web search for library card catalogue drawers and typed catalogue cards: oak drawer,
# brass label holder and pull, cream cards with a red top rule). Direction only; drawn for this post.
# Run from tools/covers: python cover_catalogue.py, then fussybowerbird check out2/fussybowerbird.html
from covers import page, render

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display'
         '&family=Public+Sans:wght@500;700&family=Courier+Prime:wght@400;700&display=block">')

TABS = [('carbon order pad', 300, 112), ('station barrier', 30, 148), ('iceberg', 330, 184),
        ('egg grading line', 60, 220)]


def cover():
    css = """
:root{--wall:oklch(30% .05 160);--cream:oklch(96% .02 85);--card:oklch(94% .025 85);--card2:oklch(89% .03 80);
 --oak:oklch(52% .09 60);--oakd:oklch(40% .08 55);--brass:oklch(78% .11 85);--ink:oklch(25% .02 60);
 --red:oklch(55% .19 28);--mute:oklch(80% .03 150)}
body{background:var(--wall);color:var(--cream);font-family:"Public Sans",sans-serif}
h1{position:absolute;left:56px;top:70px;width:500px;margin:0;font:400 70px/1.02 "DM Serif Display";
 overflow-wrap:break-word;min-width:0}
.sub{position:absolute;left:58px;top:330px;width:440px;font:500 23px/1.42 "Public Sans"}
.by{position:absolute;left:58px;bottom:46px;font:700 20px "Public Sans";color:var(--mute)}
.tab{position:absolute;left:600px;width:520px;height:120px;background:var(--card2);border-radius:6px;
 border-top:2px solid oklch(72% .04 75);box-shadow:0 -4px 8px oklch(20% .03 160 / .25)}
.tab:nth-of-type(even){background:oklch(92% .028 85)}
.tab span{position:absolute;top:6px;font:700 20px "Courier Prime";color:var(--ink);white-space:nowrap}
.front{position:absolute;left:600px;top:256px;width:520px;height:240px;background:var(--card);border-radius:6px;
 box-shadow:0 10px 24px oklch(15% .03 160 / .35)}
.rule{position:absolute;left:0;top:56px;width:520px;height:3px;background:var(--red)}
.k{position:absolute;left:26px;font:700 20px "Courier Prime";color:oklch(50% .03 60)}
.v{position:absolute;left:150px;font:700 24px "Courier Prime";color:var(--ink)}
.head{position:absolute;left:26px;top:16px;font:700 20px "Courier Prime";color:var(--ink)}
.stamp{position:absolute;left:290px;top:100px;padding:6px 16px;border:5px solid var(--red);border-radius:8px;
 font:700 34px "Courier Prime";color:var(--red);transform:rotate(-9deg);opacity:.9}
.drawer{position:absolute;left:560px;top:478px;width:600px;height:160px;background:var(--oak);
 box-shadow:0 -6px 0 var(--oakd) inset}
.holder{position:absolute;left:760px;top:504px;width:200px;height:54px;background:var(--brass);border-radius:4px}
.label{position:absolute;left:772px;top:513px;width:176px;height:36px;background:var(--cream);
 font:700 20px/36px "Courier Prime";color:var(--ink);text-align:center}
.pull{position:absolute;left:830px;top:572px;width:60px;height:30px;border:7px solid var(--brass);border-top:none;
 border-radius:0 0 34px 34px}
"""
    tabs = ''.join(f'<div class="tab" style="top:{y}px"><span style="left:{x}px">{t}</span></div>'
                   for t, x, y in TABS)
    body = f"""<h1>Covers that never repeat</h1>
<div class="sub">FussyBowerbird: your coding agent draws each cover around one object, and a Rust CLI checks it and refuses repeats.</div>
<div class="by">Open source, MIT</div>
{tabs}
<div class="front"><div class="head">covers.json</div><div class="rule"></div>
<div class="k" style="top:82px">object</div><div class="v" style="top:76px">travel adapter</div>
<div class="k" style="top:124px">post</div><div class="v" style="top:118px">opencode</div>
<div class="k" style="top:166px">logged</div><div class="v" style="top:160px">2026-12-18</div>
<div class="stamp">ALREADY USED</div></div>
<div class="drawer"></div><div class="holder"></div><div class="label">COVERS A-Z</div><div class="pull"></div>"""
    return page(FONTS, css, body)


if __name__ == '__main__':
    render('fussybowerbird', cover())
