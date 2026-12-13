# Cover for _posts/2027-01-05-n8n-workflows-small-business.md: carbonless triplicate order pad.
# Reference direction (Dec 13 2026, printers' carbonless form listings: white original, canary and pink
# copies, red serial numbers, ruled fields): three NCR slips fanned on a desk, one per workflow,
# typed fields carrying the real schedule from the post. No icons beyond n8n and Gmail marks.
# Run from tools/covers: python cover_n8nslips.py  (writes out2/n8n-workflows-small-business*.webp)
from covers import page, render, svg

def slips():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@500;700'
             '&family=Barlow+Condensed:wght@500;600&family=Cutive+Mono&display=block">')
    css = """
:root{--paper:oklch(34% .05 165);--ink:oklch(18% .02 165);--cream:oklch(96% .02 95);--white:oklch(98.5% .004 95);
 --canary:oklch(93% .09 98);--pink:oklch(88% .07 10);--red:oklch(52% .19 27);--rule:oklch(55% .06 250);--type:oklch(28% .04 260)}
body{background:var(--paper);color:var(--cream);font-family:"Familjen Grotesk",sans-serif}
h1{position:absolute;left:60px;top:58px;width:470px;font:700 64px/1 "Familjen Grotesk";letter-spacing:-.025em}
.sub{position:absolute;left:62px;top:330px;width:400px;font:500 22px/1.35 "Familjen Grotesk";color:oklch(90% .03 140)}
.by{position:absolute;left:62px;bottom:52px;display:flex;gap:14px;align-items:center;font:500 16px "Familjen Grotesk"}
.slip{position:absolute;width:390px;height:470px;padding:22px 26px;color:var(--ink);box-shadow:0 2px 0 oklch(0% 0 0/.25)}
.slip::before{content:"";position:absolute;left:10px;right:10px;top:10px;border-top:2px dashed oklch(0% 0 0/.18)}
.s1{left:560px;top:70px;background:var(--pink);transform:rotate(-7deg)}
.s2{left:650px;top:92px;background:var(--canary);transform:rotate(-1.5deg)}
.s3{left:745px;top:118px;background:var(--white);transform:rotate(5deg)}
.hd{display:flex;justify-content:space-between;align-items:baseline;margin-top:8px;font:600 26px "Barlow Condensed"}
.no{font:600 22px "Barlow Condensed";color:var(--red)}
.f{margin-top:18px;border-bottom:1.5px solid var(--rule);padding-bottom:4px}
.f b{display:block;font:500 15px "Barlow Condensed";color:var(--rule)}
.f i{font:400 21px/1.2 "Cutive Mono";font-style:normal;color:var(--type)}
.copy{position:absolute;left:26px;bottom:18px;font:500 15px "Barlow Condensed";color:var(--rule)}
.stamp{position:absolute;right:22px;bottom:16px;transform:rotate(-8deg);border:3px solid var(--red);color:var(--red);
 font:600 20px "Barlow Condensed";padding:2px 10px;border-radius:4px}
"""
    body = f"""<h1>Three n8n workflows that mind the counter</h1>
<div class="sub">Enquiry drafts you approve, invoice reminders that never repeat, appointment reminders on WhatsApp.</div>
<div class="by">{svg('n8n', 30, 'oklch(96% .02 95)')}{svg('gmail', 26, 'oklch(96% .02 95)')}<span>3 JSON exports, error handling included</span></div>
<div class="slip s1"><div class="hd">Appointment<span class="no">No. 0003</span></div>
<div class="f"><b>Trigger</b><i>booking webhook</i></div><div class="f"><b>Reminder</b><i>24 h before</i></div>
<div class="f"><b>Follow-up</b><i>2 h after</i></div><div class="copy">Customer copy</div></div>
<div class="slip s2"><div class="hd">Invoice<span class="no">No. 0002</span></div>
<div class="f"><b>Runs</b><i>daily at 09:00</i></div><div class="f"><b>Stages</b><i>-3, 0, +3, +7 days</i></div>
<div class="f"><b>Guard</b><i>last_stage</i></div><div class="copy">Office copy</div></div>
<div class="slip s3"><div class="hd">Enquiry<span class="no">No. 0001</span></div>
<div class="f"><b>Trigger</b><i>Gmail, every minute</i></div><div class="f"><b>Draft</b><i>after you tap Yes</i></div>
<div class="f"><b>Send</b><i>by you, by hand</i></div><div class="f"><b>Log</b><i>Google Sheets</i></div>
<div class="copy">Original</div><div class="stamp">Approved</div></div>"""
    return page(fonts, css, body)

if __name__ == '__main__':
    render('n8n-workflows-small-business', slips())
