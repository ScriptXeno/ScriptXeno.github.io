# Cover for _posts/2027-01-01-bangla-sales-agent-facebook-messenger.md: Dhaka rickshaw-art signboard.
# Reference direction (Dec 12 2026, Pinterest 'rickshaw art graphic design poster modern'): hand-painted Bangla
# lettering with offset shadow, folk bunting border, petal medallion, bottle green + red + marigold.
# Run from tools/covers: python cover_bnagent.py  (writes out2/bangla-sales-agent-facebook-messenger*.webp)
from covers import page, render

def bnagent():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Galada&family=Anton'
             '&family=Hind+Siliguri:wght@600;700&family=Work+Sans:wght@500;600&display=block">')
    css = """
:root{--paper:oklch(36% .085 162);--green:oklch(36% .085 162);--deep:oklch(27% .06 165);--red:oklch(56% .21 27);
 --gold:oklch(84% .16 85);--pink:oklch(66% .2 355);--cream:oklch(96% .03 90);--ink:oklch(20% .03 160)}
body{background:var(--green);color:var(--cream);font-family:"Work Sans",sans-serif}
.bunt{position:absolute;left:0;right:0;height:34px;
 background:conic-gradient(from 135deg at 50% 0,var(--red) 0 90deg,transparent 0) 0 0/34px 34px repeat-x,
 conic-gradient(from 135deg at 50% 0,var(--gold) 0 90deg,transparent 0) 17px 0/34px 34px repeat-x}
.bunt.t{top:0}.bunt.b{bottom:0;transform:scaleY(-1)}
.rule{position:absolute;left:0;right:0;height:6px;background:var(--pink)}
.rule.t{top:34px}.rule.b{bottom:34px}
.bn{position:absolute;left:62px;top:84px;font:400 168px/1 "Galada",cursive;color:var(--gold);
 text-shadow:7px 7px 0 var(--red),14px 14px 0 var(--deep)}
h1{position:absolute;left:66px;top:296px;width:640px;font:400 54px/1.04 "Anton",sans-serif;color:var(--cream)}
h1 span{color:var(--gold)}
.chain{position:absolute;left:66px;bottom:72px;display:flex;align-items:center;gap:12px;font:600 19px "Work Sans"}
.chain i{font-style:normal;color:var(--gold);font-size:22px}
.chain b{font-weight:600;background:var(--cream);color:var(--ink);padding:7px 13px;border-radius:999px}
.med{position:absolute;left:780px;top:96px;width:380px;height:380px;border-radius:50%;
 background:repeating-conic-gradient(var(--red) 0 15deg,var(--pink) 15deg 30deg)}
.med::before{content:"";position:absolute;inset:26px;border-radius:50%;background:var(--gold)}
.med::after{content:"";position:absolute;inset:44px;border-radius:50%;background:var(--deep);border:5px dotted var(--gold)}
.bub{position:absolute;left:850px;top:160px;width:240px;padding:22px 24px 20px;background:var(--cream);color:var(--ink);
 border-radius:26px 26px 26px 6px;z-index:2;box-shadow:6px 6px 0 var(--red)}
.bub .q{font:700 30px/1.15 "Hind Siliguri";}
.bub .a{margin-top:10px;font:600 17px/1.35 "Work Sans";color:oklch(40% .03 160)}
.bub .p{margin-top:12px;display:flex;justify-content:space-between;align-items:baseline;border-top:2px dashed oklch(70% .03 160);padding-top:10px}
.bub .p span{font:600 15px "Work Sans"}
.bub .p strong{font:400 34px "Anton";color:var(--red)}
.tag{position:absolute;left:930px;top:420px;z-index:3;background:var(--red);color:var(--cream);font:400 26px "Anton";
 padding:6px 18px;transform:rotate(-6deg);box-shadow:4px 4px 0 var(--deep)}
"""
    body = """<div class="bunt t"></div><div class="rule t"></div><div class="rule b"></div><div class="bunt b"></div>
<div class="bn">দাম কত?</div>
<h1>A Bangla sales agent that <span>sells inside Messenger</span></h1>
<div class="chain"><b>comment</b><i>→</i><b>private reply</b><i>→</i><b>voice note</b><i>→</i><b>courier booked</b></div>
<div class="med"></div>
<div class="bub"><div class="q">XL hobe, ভাইয়া?</div><div class="a">Yes, XL in stock. Delivery inside Dhaka tomorrow.</div>
<div class="p"><span>COD</span><strong>৳1,250</strong></div></div>
<div class="tag">BOOKED</div>"""
    return page(fonts, css, body)

if __name__ == '__main__':
    render('bangla-sales-agent-facebook-messenger', bnagent())
