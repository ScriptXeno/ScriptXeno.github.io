# Cover for _posts/2027-01-01-bangla-sales-agent-facebook-messenger.md: a thermal-printed courier waybill.
# Run from tools/covers: python cover_bnagent.py  (writes out2/bangla-sales-agent-facebook-messenger*.webp)
from covers import page, render

def bnagent():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700'
             '&family=Hind+Siliguri:wght@500;600;700&family=Space+Mono:wght@400;700&family=Work+Sans:wght@400;500&display=block">')
    css = """
:root{--paper:oklch(93% .03 75);--slip:oklch(98.5% .004 90);--ink:oklch(22% .02 260);--muted:oklch(47% .02 260);
 --green:oklch(52% .13 155);--red:oklch(55% .19 28);--rule:oklch(80% .01 260);
 --display:"Fraunces",Georgia,serif;--bn:"Hind Siliguri",sans-serif;--mono:"Space Mono",monospace;--body:"Work Sans",sans-serif}
body{color:var(--ink);font-family:var(--body)}
h1{position:absolute;left:58px;top:64px;width:560px;font:700 60px/1.06 var(--display);letter-spacing:-.015em}
h1 .bn{font:700 64px/1 var(--bn);color:var(--green)}
.sub{position:absolute;left:62px;top:236px;width:520px;font:400 23px/1.4 var(--body);color:var(--muted)}
.steps{position:absolute;left:62px;bottom:60px;display:flex;gap:10px;font:500 16px var(--body)}
.steps span{border:1.5px solid var(--ink);border-radius:3px;padding:7px 11px}
.steps span:last-child{background:var(--ink);color:var(--slip)}
.slip{position:absolute;left:676px;top:-6px;width:452px;height:612px;background:var(--slip);transform:rotate(2.2deg);
 box-shadow:5px 7px 0 oklch(84% .03 75);padding:34px 34px 0;font-family:var(--mono)}
.slip::after{content:"";position:absolute;left:0;right:0;bottom:-11px;height:12px;
 background:radial-gradient(circle at 8px 0,transparent 7px,var(--slip) 7.5px) 0 0/16px 12px repeat-x}
.co{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px dashed var(--ink);padding-bottom:12px;font:700 21px var(--mono)}
.co small{font:400 14px var(--mono);color:var(--muted)}
.f{display:grid;grid-template-columns:118px 1fr;gap:6px;padding:10px 0;border-bottom:1px dashed var(--rule);font:400 15px/1.35 var(--mono)}
.f b{font-weight:400;color:var(--muted)}
.f .bn{font:600 22px/1.2 var(--bn)}
.cod{display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-bottom:2px dashed var(--ink)}
.cod span{font:400 15px var(--mono);color:var(--muted)}
.cod strong{font:700 34px var(--mono)}
.bar{margin-top:20px;height:84px;background:repeating-linear-gradient(90deg,var(--ink) 0 3px,transparent 3px 5px,var(--ink) 5px 6px,transparent 6px 9px,var(--ink) 9px 13px,transparent 13px 15px,var(--ink) 15px 16px,transparent 16px 21px)}
.trk{margin-top:8px;text-align:center;font:700 18px var(--mono);letter-spacing:.12em}
.stamp{position:absolute;right:26px;top:392px;border:3px solid var(--red);color:var(--red);font:700 20px var(--mono);
 padding:6px 12px;transform:rotate(-9deg);border-radius:4px;background:var(--slip)}
"""
    body = """<h1>From <span class="bn">“দাম কত?”</span> to a booked parcel</h1>
<div class="sub">A Facebook Messenger sales agent in Node.js: comment-to-DM, Banglish replies, voice notes and courier booking.</div>
<div class="steps"><span>comment</span><span>private reply</span><span>order</span><span>courier API</span></div>
<div class="slip">
 <div class="co">CONSIGNMENT<small>COD · Dhaka</small></div>
 <div class="f"><b>comment</b><span class="bn">দাম কত? XL hobe?</span></div>
 <div class="f"><b>intent</b><span>price, size</span></div>
 <div class="f"><b>source</b><span>voice note, 0:42</span></div>
 <div class="f"><b>phone</b><span>01X-XXXX-XXXX ✓</span></div>
 <div class="f"><b>history</b><span>delivered 9 / returned 0</span></div>
 <div class="cod"><span>collect</span><strong>৳1,250</strong></div>
 <div class="bar"></div>
 <div class="trk">TRACKING · SAMPLE-0001</div>
 <div class="stamp">BOOKED</div>
</div>"""
    return page(fonts, css, body)

if __name__ == '__main__':
    render('bangla-sales-agent-facebook-messenger', bnagent())
