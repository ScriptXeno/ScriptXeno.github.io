# Cover for _posts/2027-01-25-best-php-email-library.md: a red pillar post box whose collection-times plate lists PHP
# mail libraries by their latest release; the abandoned ones carry an OUT OF USE sticker.
# Reference direction (2026-12-23, web search for cast-iron pillar box collection plates and enamel signs: white plate
# with black condensed caps, red cast body, black base). Direction only; drawn for this post.
# Run from tools/covers: python cover_postbox.py, then fussybowerbird check out2/php-mail.html
from covers import page, render

FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800'
         '&family=Barlow+Condensed:wght@600;700&family=IBM+Plex+Sans:wght@500&display=block">')

ROWS = [('Symfony Mailer', '15 Dec 2026', False), ('PHPMailer', '7 Dec 2026', False),
        ('SwiftMailer', 'Oct 2021', True), ('Laminas Mail', 'Nov 2023', True)]


def cover():
    css = """
:root{--paper:oklch(95% .02 90);--ink:oklch(22% .02 260);--red:oklch(52% .2 27);--redd:oklch(42% .17 27);
 --black:oklch(20% .01 260);--plate:oklch(97% .005 90);--yel:oklch(86% .16 95);--mute:oklch(45% .02 260)}
body{background:var(--paper);color:var(--ink);font-family:"IBM Plex Sans",sans-serif}
h1{position:absolute;left:60px;top:66px;width:560px;margin:0;font:800 74px/1.0 "Bricolage Grotesque";
 overflow-wrap:break-word;min-width:0}
.sub{position:absolute;left:62px;top:345px;width:470px;font:500 25px/1.4 "IBM Plex Sans"}
.by{position:absolute;left:62px;bottom:50px;font:500 21px "IBM Plex Sans";color:var(--mute)}
.cap{position:absolute;left:700px;top:20px;width:420px;height:80px;background:var(--redd);border-radius:200px 200px 0 0}
.body{position:absolute;left:720px;top:96px;width:380px;height:534px;background:var(--red)}
.slot{position:absolute;left:800px;top:124px;width:220px;height:22px;background:var(--black);border-radius:11px}
.base{position:absolute;left:700px;top:600px;width:420px;height:30px;background:var(--black)}
.plate{position:absolute;left:752px;top:176px;width:316px;height:330px;background:var(--plate);border-radius:10px;
 box-shadow:0 0 0 5px var(--black) inset}
.ph{position:absolute;left:752px;top:196px;width:316px;text-align:center;font:700 26px "Barlow Condensed";
 color:var(--black);letter-spacing:.02em}
.row{position:absolute;left:778px;width:264px;height:52px;border-top:2px solid var(--black)}
.row b{position:absolute;left:0;top:6px;font:700 25px "Barlow Condensed";color:var(--black)}
.row.dead b{text-decoration:line-through;text-decoration-thickness:3px}
.row i{position:absolute;right:0;top:9px;font:600 21px "Barlow Condensed";font-style:normal;color:var(--black)}
.out{position:absolute;right:-22px;top:4px;padding:2px 10px;background:var(--yel);font:700 22px "Barlow Condensed";
 color:var(--black);transform:rotate(-6deg)}
"""
    rows = ''
    for k, (name, date, dead) in enumerate(ROWS):
        y = 250 + k * 62
        tag = '<span class="out">OUT OF USE</span>' if dead else ''
        rows += f'<div class="row{" dead" if dead else ""}"{" data-covered" if dead else ""} style="top:{y}px"><b>{name}</b><i>{date}</i>{tag}</div>'
    body = f"""<h1>The best PHP email library in 2026</h1>
<div class="sub">We checked all 1,827 mail packages on Packagist: which library to use, and which to drop.</div>
<div class="by">ScriptXeno, original data</div>
<div class="cap"></div><div class="body"></div><div class="slot"></div><div class="base"></div>
<div class="plate"></div><div class="ph">LAST COLLECTION</div>{rows}"""
    return page(FONTS, css, body)


if __name__ == '__main__':
    render('php-mail', cover())
