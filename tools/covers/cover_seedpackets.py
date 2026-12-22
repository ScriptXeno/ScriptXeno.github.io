# Cover for _posts/2027-02-04-listmonk-vs-mautic-vs-phplist.md: three seed packets on terracotta. The radish is quick and
# needs nothing (listmonk), the climbing bean needs a frame (Mautic's cron jobs), the squash is the old variety (phpList).
# Reference direction (2026-12-23): mid-century paper seed packets; direction only, drawn for this post.
# Run from tools/covers: python cover_seedpackets.py, then fussybowerbird check out2/seed-packets.html
from covers import page, render

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caprasimo&family=Figtree:wght@500;600;700&display=block">'
W, H = 226, 478


def leaf(x, y, rot, s=1, c='var(--leaf)'):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0C-26-22-28-62 0-92C28-62 26-22 0 0z" fill="{c}"/>'
            f'<path d="M0-4V-76M0-26l-13-12M0-26l13-12M0-48l-11-11M0-48l11-11" stroke="var(--vein)" stroke-width="3" fill="none" stroke-linecap="round"/></g>')


def radish():
    return (leaf(100, 176, -34, 1.05) + leaf(126, 176, 34, 1.05) + leaf(113, 180, 0, 1.25)
            + '<path d="M113 170c44 0 66 26 66 60c0 40-34 62-54 76c-6 6-8 26-14 48c-4-22-6-42-12-48c-20-14-52-36-52-76c0-34 22-60 66-60z" fill="var(--rad)"/>'
              '<path d="M76 282c14 12 24 18 26 26c4 14 6 28 9 46c5-20 7-36 12-46c6-8 18-16 30-26c-24 10-54 10-77 0z" fill="var(--cream)"/>'
              '<path d="M66 214c4-14 14-22 26-25" stroke="var(--cream)" stroke-width="7" fill="none" stroke-linecap="round"/>')


def bean():
    poles = '<path d="M46 362L113 104L180 362M72 262H154M58 316H168" stroke="var(--pole)" stroke-width="9" fill="none" stroke-linecap="round"/>'
    vine = '<path d="M62 362c-20-40 40-44 34-78s-34-30-14-60s54-22 40-58s-22-30-9-58" stroke="var(--leaf)" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M164 362c18-46-38-52-30-84s34-32 12-62" stroke="var(--leaf)" stroke-width="8" fill="none" stroke-linecap="round"/>'
    pod = lambda x, y, r: (f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 0c18 14 20 62 2 92c-24-22-24-70-2-92z" fill="var(--pod)"/>'
                           '<g fill="var(--vein)"><circle cx="-2" cy="26" r="6"/><circle cx="-3" cy="46" r="6.5"/><circle cx="-1" cy="66" r="6"/></g></g>')
    return poles + vine + leaf(96, 284, -78, .55) + leaf(122, 170, 72, .55) + leaf(146, 220, 60, .55) + leaf(80, 226, -70, .5) + pod(134, 250, -14) + pod(66, 262, 16) + pod(108, 158, 8)


def squash():
    ribs = ''.join(f'<ellipse cx="{113+dx}" cy="276" rx="{rx}" ry="{ry}" fill="{c}"/>' for dx, rx, ry, c in
                   ((-56, 36, 62, 'var(--sq2)'), (56, 36, 62, 'var(--sq2)'), (-31, 37, 71, 'var(--sq)'), (31, 37, 71, 'var(--sq)'), (0, 32, 76, 'var(--sq3)')))
    return (leaf(136, 206, 52, .92) + leaf(82, 206, -52, .9) + ribs
            + '<path d="M104 208c2-24-6-34-18-46l20-10c14 14 20 32 18 56z" fill="var(--stem)"/>'
              '<path d="M132 176c30-34 50-6 34 8s-26-10-6-14" stroke="var(--leaf)" stroke-width="6" fill="none" stroke-linecap="round"/>')


def packet(x, y, rot, bg, band, art, name, line):
    return (f'<g transform="translate({x} {y}) rotate({rot} {W/2} {H/2})"><path d="M8 12H{W+8}V{H+12}H8z" fill="var(--shade)"/>'
            f'<path d="M0 0H{W}V{H}H0z" fill="{bg}"/><path d="M0 0H{W}V30H0z" fill="var(--flap)"/><path d="M0 30H{W}" stroke="var(--ink)" stroke-width="2" stroke-dasharray="7 6"/>'
            f'<path d="M0 {H-104}H{W}V{H}H0z" fill="{band}"/>{art}'
            f'<text x="{W/2}" y="{H-58}" text-anchor="middle" class="nm">{name}</text><text x="{W/2}" y="{H-25}" text-anchor="middle" class="ln">{line}</text></g>')


def cover():
    css = """
:root{--soil:oklch(66% .135 42);--shade:oklch(54% .125 40);--ink:oklch(25% .05 30);--cream:oklch(97% .02 90);--flap:oklch(93% .03 90);
 --p1:oklch(88% .06 215);--p2:oklch(91% .1 95);--p3:oklch(88% .07 350);--leaf:oklch(52% .13 145);--vein:oklch(80% .13 130);--rad:oklch(56% .21 15);
 --pole:oklch(56% .08 60);--pod:oklch(64% .16 138);--sq:oklch(72% .17 60);--sq2:oklch(65% .17 52);--sq3:oklch(77% .16 68);--stem:oklch(45% .09 130)}
body{background:var(--soil);color:var(--ink);font-family:"Figtree",sans-serif}
svg.art{position:absolute;inset:0}
.nm{font:400 40px "Caprasimo";fill:var(--ink)}
.ln{font:700 22px "Figtree";fill:var(--ink)}
h1{position:absolute;left:56px;top:62px;width:350px;margin:0;font:400 68px/1.02 "Caprasimo";overflow-wrap:break-word;min-width:0}
.sub{position:absolute;left:58px;top:440px;width:320px;font:600 26px/1.32 "Figtree"}
.by{position:absolute;left:58px;bottom:50px;font:600 20px "Figtree"}
"""
    art = ('<svg class="art" width="1200" height="630" viewBox="0 0 1200 630">'
           + packet(420, 78, -3, 'var(--p1)', 'var(--cream)', radish(), 'listmonk', 'One binary, no cron')
           + packet(676, 66, 1.5, 'var(--p2)', 'var(--cream)', bean(), 'Mautic', 'Climbs on cron jobs')
           + packet(930, 82, -1.5, 'var(--p3)', 'var(--cream)', squash(), 'phpList', 'Any PHP hosting') + '</svg>')
    return page(FONTS, css, f"""{art}<h1>Three ways to grow a mailing list</h1>
<div class="sub">Which one to self-host, and what to patch first.</div><div class="by">ScriptXeno</div>""")


if __name__ == '__main__':
    render('seed-packets', cover())
