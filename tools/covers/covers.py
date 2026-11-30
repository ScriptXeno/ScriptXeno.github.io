# ScriptXeno covers, second pass. Four distinct print materials (Hallmark themes riso, blueprint, brutal,
# sport), one per post, each with its own tokens, faces and composition. No glow, no gradients, no drawn
# app windows, no tracked-caps eyebrows, no status dots. Real marks (Simple Icons 16.39.0, project repos)
# and real artifacts from each post. Render: headless Chrome at 2x, Lanczos down to 1200x630 webp.
import os, re, subprocess, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = os.path.join(HERE, 'icons')
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

def svg(name, size, color='currentColor', style=''):
    s = open(os.path.join(ICONS, name + '.svg'), encoding='utf-8').read()
    s = re.sub(r'<title>.*?</title>', '', s)
    s = re.sub(r'<\?xml.*?\?>|<!--.*?-->', '', s, flags=re.S)
    if name in ('mailcow', 'stalwart', 'dms'):
        s = re.sub(r'\s(width|height)="[^"]*"', '', s, count=2)
        s = s.replace('<svg', '<svg height="%d"' % size, 1)
        return f'<span class="mk" style="height:{size}px;{style}">{s}</span>'
    return f'<span class="mk" style="{style}">' + s.replace('<svg ', f'<svg width="{size}" height="{size}" fill="{color}" ', 1) + '</span>'

FRAME = """*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:630px;overflow:clip;background:var(--paper)}
.mk{display:inline-flex;align-items:center}.mk svg{display:block}
"""

def page(fonts, css, body):
    return (f'<!doctype html><html><head><meta charset="utf-8">{fonts}<style>{FRAME}{css}</style></head>'
            f'<body>{body}</body></html>')

GRAIN = """<svg width="0" height="0" style="position:absolute"><filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.4 -.55"/></filter></svg>"""

# ---------------------------------------------------------------- 1. hooks: risograph, two drums
def hooks():
    fonts = ('<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@800,700&display=block">'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,500;7..72,600&family=JetBrains+Mono:wght@500&display=block">')
    css = """
:root{--paper:oklch(97% .011 90);--paper-2:oklch(93.5% .034 356);--ink:oklch(40% .165 265);--muted:oklch(50% .115 265);
 --rule:oklch(85% .045 265);--pink:oklch(68% .235 356);--display:"Cabinet Grotesk",sans-serif;--body:"Literata",serif;--code:"JetBrains Mono",monospace}
body{color:var(--ink);font-family:var(--body)}
.grain{position:absolute;inset:0;filter:url(#grain);opacity:.10;pointer-events:none;mix-blend-mode:multiply;background:var(--ink)}
.brand{position:absolute;left:64px;top:52px;display:flex;align-items:center;gap:12px;font:500 19px var(--body)}
.head{position:absolute;left:56px;top:96px;font:800 236px/.86 var(--display);letter-spacing:-.045em}
.head .pk{position:absolute;left:4px;top:4px;color:var(--pink);mix-blend-mode:multiply;z-index:0}
.head .bl{position:relative;z-index:1;mix-blend-mode:multiply}
.sub{position:absolute;left:64px;top:330px;width:520px;font:400 30px/1.25 var(--body)}
.twelve{position:absolute;left:64px;bottom:52px;display:flex;align-items:flex-end;gap:16px}
.twelve b{font:800 124px/.8 var(--display);letter-spacing:-.04em;position:relative}
.twelve b::after{content:"";position:absolute;left:-10px;right:-14px;top:38%;height:48%;background:var(--pink);mix-blend-mode:multiply}
.twelve span{font:500 21px/1.25 var(--body);padding-bottom:6px}
.sched{position:absolute;left:676px;top:56px;width:468px}
.sched h3{font:600 17px var(--body);color:var(--muted);padding-bottom:10px;border-bottom:1.5px solid var(--ink)}
.row{display:grid;grid-template-columns:1fr 128px;align-items:center;height:47px;border-bottom:1px solid var(--rule);position:relative}
.row .n{font:700 25px var(--display);letter-spacing:-.01em;position:relative;z-index:1}
.row .c{font:500 16px var(--body);color:var(--muted);text-align:right}
.row.blk::before{content:"";position:absolute;left:-10px;top:8px;bottom:8px;width:62%;background:var(--pink);mix-blend-mode:multiply;border-radius:2px}
.row.blk .c{color:var(--ink)}
.code{position:absolute;left:676px;bottom:52px;width:468px;font:500 15.5px/1.6 var(--code);white-space:pre;color:var(--ink);
 padding:14px 16px;background:var(--paper-2);border-radius:2px}
"""
    ev = [('SessionStart', 'never blocks', 0), ('UserPromptSubmit', 'exit 2 blocks', 1), ('PreToolUse', 'exit 2 blocks', 1),
          ('PostToolUse', 'never blocks', 0), ('Notification', 'never blocks', 0), ('Stop', 'exit 2 blocks', 1)]
    rows = ''.join(f'<div class="row{" blk" if b else ""}"><span class="n">{n}</span><span class="c">{c}</span></div>' for n, c, b in ev)
    code = '"Stop": [{ "hooks": [{\n  "type": "command",\n  "command": "py -3 memory_nudge.py",\n  "timeout": 30 }] }]'
    body = f'''{GRAIN}
<div class="brand">{svg("claude", 30, "var(--ink)")}Claude Code, a field guide</div>
<div class="head"><span class="pk">Hooks</span><span class="bl">Hooks</span></div>
<div class="sub">Working configs for every event that matters, and the Windows details.</div>
<div class="twelve"><b>12</b><span>real examples,<br>Windows included</span></div>
<div class="sched"><h3>Six events you will use first</h3>{rows}</div>
<div class="code">{code}</div>
<div class="grain"></div>'''
    return page(fonts, css, body)

# ---------------------------------------------------------------- 2. email: cyanotype blueprint
def email():
    fonts = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@600&family=IBM+Plex+Sans:wght@400;500&family=IBM+Plex+Mono:wght@400;500&display=block">'
    css = """
:root{--paper:oklch(35% .105 256);--paper-3:oklch(26.5% .095 258);--ink:oklch(97% .012 240);--muted:oklch(80% .045 244);
 --rule:oklch(93% .02 240 / .85);--rule-2:oklch(93% .02 240 / .32);--grid:oklch(97% .01 240 / .08);--grid-2:oklch(97% .01 240 / .18);
 --display:"Chakra Petch",sans-serif;--body:"IBM Plex Sans",sans-serif;--mono:"IBM Plex Mono",monospace}
body{color:var(--ink);font-family:var(--body)}
.sheet{position:absolute;inset:20px;border:1px solid var(--rule);
 background:linear-gradient(var(--grid-2) 1px,transparent 1px) 0 0/120px 120px,linear-gradient(90deg,var(--grid-2) 1px,transparent 1px) 0 0/120px 120px,
 linear-gradient(var(--grid) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,var(--grid) 1px,transparent 1px) 0 0/24px 24px}
.sheet::after{content:"";position:absolute;inset:5px;border:1px solid var(--rule-2)}
h1{position:absolute;left:60px;top:58px;font:600 64px/1.02 var(--display);letter-spacing:-.012em;text-transform:uppercase;width:640px}
.box{position:absolute;border:1px solid var(--rule);background:var(--paper)}
.box::after{content:"";position:absolute;inset:4px;border:1px solid var(--rule-2)}
.lbl{font:500 15px var(--body);color:var(--muted)}
.val{font:500 17px var(--mono)}
.wire{position:absolute;height:0;border-top:1.5px solid var(--rule)}
.arrow{position:absolute;width:0;height:0;border-left:11px solid var(--ink);border-top:6px solid transparent;border-bottom:6px solid transparent}
.dim{position:absolute;height:0;border-top:1px solid var(--rule)}
.dim::before,.dim::after{content:"";position:absolute;top:-8px;width:16px;height:1px;background:var(--ink);transform:rotate(-45deg)}
.dim::before{left:-8px}.dim::after{right:-8px}
.ext{position:absolute;width:0;border-left:1px solid var(--rule-2)}
.port{position:absolute;font:600 50px/1 var(--display)}
.zone{position:absolute;left:60px;top:448px;font:400 15px/1.7 var(--mono);color:var(--muted);white-space:pre}
.zone b{color:var(--ink);font-weight:500}
.tb{position:absolute;right:25px;bottom:25px;background:var(--paper);display:grid;grid-template-columns:170px 170px;border-left:1px solid var(--rule);border-top:1px solid var(--rule)}
.tb>div{padding:9px 12px;border-right:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.tb .k{font:400 12.5px var(--body);color:var(--muted)}.tb .v{font:600 18px var(--display)}
.logos{position:absolute;display:flex;align-items:center;gap:20px}
.white svg{filter:brightness(0) invert(1)}
"""
    body = f'''<div class="sheet"></div>
<h1>Self-hosted email server</h1>
<div class="box" style="left:60px;top:240px;width:220px;height:118px;padding:18px 20px"><div class="lbl">Sending server</div><div class="val" style="margin-top:8px">mail.sender.net</div><div class="lbl" style="margin-top:8px">looks up MX</div></div>
<div class="wire" style="left:280px;top:299px;width:150px"></div><div class="arrow" style="left:428px;top:293px"></div>
<div class="port" style="left:300px;top:240px">:25</div>
<div class="box" style="left:444px;top:212px;width:372px;height:176px;padding:18px 20px">
  <div class="lbl">Your server, one of 12 compared</div>
  <div class="logos white" style="position:static;margin-top:16px;gap:22px">{svg("mailcow", 46)}{svg("dms", 46)}{svg("stalwart", 22)}</div>
  <div class="logos" style="position:static;margin-top:16px;gap:18px">{svg("dovecot", 26, "var(--ink)")}{svg("roundcube", 26, "var(--ink)")}{svg("docker", 28, "var(--ink)")}{svg("letsencrypt", 26, "var(--ink)")}</div>
</div>
<div class="wire" style="left:816px;top:299px;width:150px"></div><div class="arrow" style="left:964px;top:293px"></div>
<div class="box" style="left:978px;top:240px;width:162px;height:118px;padding:18px 20px"><div class="lbl">Inbox</div><div class="val" style="margin-top:8px">IMAP, JMAP</div><div class="lbl" style="margin-top:8px">webmail</div></div>
<div class="ext" style="left:444px;top:392px;height:22px"></div><div class="ext" style="left:816px;top:392px;height:22px"></div>
<div class="dim" style="left:444px;top:408px;width:372px"></div>
<div style="position:absolute;left:444px;top:414px;width:372px;text-align:center" class="val">RAM 512 MB to 6 GiB</div>
<div class="zone"><b>MX</b>     10 mail.example.com.
<b>TXT</b>    "v=spf1 mx -all"
<b>_dmarc</b> "v=DMARC1; p=none"</div>
<div class="tb"><div><div class="k">Servers compared</div><div class="v">12</div></div><div><div class="k">Port 25 rules checked</div><div class="v">9</div></div>
<div><div class="k">Data collected</div><div class="v">30 Nov 2026</div></div><div><div class="k">Sheet</div><div class="v">scriptxeno</div></div></div>'''
    return page(fonts, css, body)

# ---------------------------------------------------------------- 3. code review: brutal boxed poster
def review():
    fonts = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;700;900&family=JetBrains+Mono:wght@500&display=block">'
    css = """
:root{--paper:oklch(97.5% .006 95);--paper-2:oklch(94% .007 95);--ink:oklch(10% .006 95);--muted:oklch(40% .008 95);
 --acid:oklch(90% .19 105);--del:oklch(62% .2 27);--display:"Libre Franklin",sans-serif;--code:"JetBrains Mono",monospace}
body{color:var(--ink);font-family:var(--display)}
.g{position:absolute;inset:28px;display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);grid-template-rows:minmax(0,1fr) 104px;border:3px solid var(--ink)}
.c{border-right:3px solid var(--ink);border-bottom:3px solid var(--ink);position:relative;overflow:clip}
.c:nth-child(2n){border-right:0}.c.last{border-bottom:0}
h1{font:900 104px/.92 var(--display);letter-spacing:-.04em;text-transform:uppercase;padding:26px 28px 0}
.lede{position:absolute;left:28px;bottom:22px;right:28px;font:400 21px/1.35 var(--display)}
.diff{font:500 18px/1 var(--code)}
.ln{display:grid;grid-template-columns:52px minmax(0,1fr);height:46px;align-items:center;border-bottom:1px solid var(--ink);white-space:pre}
.ln .no{text-align:center;border-right:1px solid var(--ink);height:100%;display:flex;align-items:center;justify-content:center;color:var(--muted)}
.ln .tx{padding-left:14px}
.nl{display:inline-block}
.ln.d .tx{text-decoration:line-through;text-decoration-thickness:2px;color:var(--muted)}
.ln.a{background:var(--acid)}
.note{padding:18px 22px;font:400 19px/1.4 var(--display)}
.note b{font-weight:900;text-transform:uppercase;font-size:15px;display:inline-block;background:var(--ink);color:var(--paper);padding:4px 8px;margin-right:10px;vertical-align:2px}
.note code{font:500 17px var(--code);background:var(--paper-2);padding:0 5px}
.strip{display:flex;align-items:center;height:100%}
.strip .cell{height:100%;display:flex;align-items:center;justify-content:center;border-right:1px solid var(--ink);flex:1}
.strip .cell:last-child{border-right:0}
.big{display:flex;align-items:center;gap:16px;padding:0 26px;height:100%}
.big b{font:900 70px/1 var(--display);letter-spacing:-.04em}
.big span{font:700 19px/1.2 var(--display)}
"""
    lines = [('41', 'export function total(items) {', ''), ('42', '  let sum = 0;', ''),
             ('43', '  for (let i = 0; i <= items.length; i++) {', 'd'), ('43', '  for (let i = 0; i < items.length; i++) {', 'a'),
             ('44', '    sum += items[i].price * items[i].qty;', '')]
    rows = ''.join(f'<div class="ln {k}"><span class="no">{n}</span><span class="tx">{t.replace("<=", "<span class=nl>&lt;</span>=").replace("< ", "&lt; ")}</span></div>' for n, t, k in lines)
    body = f'''<div class="g">
<div class="c"><h1>AI code<br>review<br>tools</h1><div class="lede">Free tiers, prices and platforms, checked 30 Nov 2026.</div></div>
<div class="c"><div class="diff">{rows}</div><div class="note"><b>Bug</b>Off-by-one: <code><span class="nl">&lt;</span>=</code> reads past the end of <code>items</code>. The AI reviewer caught it; the fix is the yellow line.</div></div>
<div class="c last"><div class="big"><b>17</b><span>tools compared,<br>free tier to enterprise</span></div></div>
<div class="c last"><div class="strip">
<div class="cell">{svg("github", 40, "var(--ink)")}</div><div class="cell">{svg("gitlab", 40, "var(--ink)")}</div><div class="cell">{svg("bitbucket", 38, "var(--ink)")}</div><div class="cell">{svg("gitea", 42, "var(--ink)")}</div><div class="cell">{svg("forgejo", 38, "var(--ink)")}</div></div></div>
</div>'''
    return page(fonts, css, body)

# ---------------------------------------------------------------- 4. local LLM: results sheet
def localllm():
    fonts = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Saira+Condensed:wght@600;800&family=Albert+Sans:wght@400;500&family=JetBrains+Mono:wght@500&display=block">'
    css = """
:root{--paper:oklch(98% .005 250);--paper-2:oklch(95% .006 250);--ink:oklch(16% .08 260);--muted:oklch(50% .02 250);
 --rule:oklch(78% .008 250);--rule-2:oklch(36% .06 255);--volt:oklch(88% .2 120);
 --display:"Saira Condensed",sans-serif;--body:"Albert Sans",sans-serif;--mono:"JetBrains Mono",monospace}
body{color:var(--ink);font-family:var(--body)}
.left{position:absolute;left:56px;top:48px;width:470px;bottom:48px}
h1{font:800 88px/.94 var(--display);letter-spacing:-.015em;text-transform:uppercase}
.sub{font:400 21px/1.35 var(--body);margin-top:20px;width:400px}
.fig{position:absolute;left:0;bottom:0}
.fig b{display:inline-block;font:800 104px/.8 var(--display);background:var(--volt);padding:12px 16px 0 12px;font-variant-numeric:tabular-nums}
.fig span{display:block;font:500 16px var(--body);color:var(--muted);margin-top:10px}
.tbl{position:absolute;left:540px;top:48px;width:604px;border-top:2px solid var(--rule-2);border-bottom:2px solid var(--rule-2)}
.th,.tr{display:grid;grid-template-columns:40px minmax(0,1fr) 118px 74px 92px;align-items:center}
.th{height:34px;font:500 13.5px var(--body);color:var(--muted);border-bottom:1px solid var(--rule)}
.tr{height:45.5px;border-bottom:1px solid var(--rule)}.tr:last-child{border-bottom:0}
.pos{font:800 24px var(--display)}
.m{font:600 22px var(--display);letter-spacing:.005em}
.mach{font:400 15px var(--body);color:var(--muted)}
.p{font:800 26px var(--display);font-variant-numeric:tabular-nums}
.s{font:500 16px var(--mono);text-align:right}
.tr.lead .p{background:var(--volt);padding:0 6px;justify-self:start}
.logos{position:absolute;left:540px;bottom:44px;display:flex;align-items:center;gap:26px;font:500 14px var(--body);color:var(--muted)}
"""
    rows = [('1', 'Claude Sonnet', 'cloud', '12', 'n/a'), ('2', 'Claude Haiku', 'cloud', '12', 'n/a'),
            ('3', 'qwen3.5:4b', 'RTX 3050', '8', '9.7'), ('4', 'qwen3.5:4b', 'ThinkPad, CPU', '8', '4.7'),
            ('5', 'qwen2.5-coder:7b', 'RTX 3050', '7', '7.7'), ('6', 'qwen2.5-coder:3b', 'RTX 3050', '6', '69.1'),
            ('7', 'qwen2.5-coder:1.5b', 'ThinkPad, CPU', '6', '14.0'), ('8', 'qwen3.5:2b', 'ThinkPad, CPU', '4', '7.4'),
            ('9', 'qwen3.5:0.8b', 'ThinkPad, CPU', '0', '11.7')]
    trs = ''.join(f'<div class="tr{" lead" if i == 2 else ""}"><span class="pos">{p}</span><span class="m">{m}</span><span class="mach">{h}</span><span class="p">{v}</span><span class="s">{s}</span></div>' for i, (p, m, h, v, s) in enumerate(rows))
    body = f'''<div class="left"><h1>Local LLM<br>for coding,<br>tested</h1>
<div class="sub">An old ThinkPad and a 4 GB RTX 3050 against Claude, on 12 unit-tested tasks.</div>
<div class="fig"><b>8/12</b><span>best local result, qwen3.5:4b</span></div></div>
<div class="tbl"><div class="th"><span>#</span><span>Model</span><span>Machine</span><span>Passed</span><span style="text-align:right">tokens/s</span></div>{trs}</div>
<div class="logos">{svg("ollama", 30, "var(--ink)")}{svg("nvidia", 32, "var(--ink)")}{svg("intel", 32, "var(--ink)")}{svg("claude", 30, "var(--ink)")}<span>Ollama 0.40, 30 Nov 2026</span></div>'''
    return page(fonts, css, body)

# ---------------------------------------------------------------- 5. trending repos: newsprint front page
def trending():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Zilla+Slab:wght@700'
             '&family=Spectral:wght@400;500&family=Libre+Franklin:wght@500&display=block">')
    css = """
:root{--paper:oklch(94% .011 92);--paper-2:oklch(90.5% .015 88);--ink:oklch(17% .012 60);--muted:oklch(46% .014 60);
 --rule:oklch(68% .016 75);--rule-2:oklch(34% .012 60);--brick:oklch(44% .13 32);
 --display:"Zilla Slab",serif;--body:"Spectral",serif;--agate:"Libre Franklin",sans-serif}
body{color:var(--ink);font-family:var(--body)}
.mast{position:absolute;left:48px;right:48px;top:30px;display:grid;grid-template-columns:1fr auto 1fr;align-items:end;padding-bottom:10px}
.mast .l,.mast .r{font:500 15px var(--body);color:var(--muted)}.mast .r{text-align:right}
.mast .t{font:700 58px/1 var(--display);letter-spacing:-.02em;display:flex;align-items:center;gap:14px}
.dbl{position:absolute;left:48px;right:48px;height:4px;border-top:1px solid var(--rule-2);border-bottom:1px solid var(--rule-2)}
h1{position:absolute;left:48px;right:48px;top:128px;font:700 50px/1.05 var(--display);letter-spacing:-.02em}
.cols{position:absolute;left:48px;right:48px;top:262px;bottom:34px;display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.25fr) minmax(0,1fr)}
.col{padding:0 22px;border-left:1px solid var(--rule)}.col:first-child{padding-left:0;border-left:0}.col:last-child{padding-right:0}
.kick{font:500 15px var(--body);color:var(--muted);padding-bottom:8px;border-bottom:1px solid var(--rule);margin-bottom:6px}
.box b{display:block;font:700 46px/1 var(--display);letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.box span{display:block;font:400 15.5px/1.3 var(--body);margin:4px 0 12px}
.box .brick{color:var(--brick)}
.li{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:baseline;border-bottom:1px solid var(--rule);padding:6px 0}
.li .n{font:700 19px var(--display)}.li .d{font:400 13.5px var(--body);color:var(--muted);display:block}
.li .s{font:500 16px var(--agate);font-variant-numeric:tabular-nums}
.bars{display:flex;align-items:flex-end;gap:18px;height:190px;margin-top:10px;border-bottom:1px solid var(--rule-2)}
.bar{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.bar i{display:block;width:100%;background:var(--ink)}
.bar em{font:500 15px var(--agate);font-style:normal;margin-bottom:6px;font-variant-numeric:tabular-nums}
.bl{display:flex;gap:18px;margin-top:6px}.bl span{flex:1;text-align:center;font:500 14px var(--body);color:var(--muted)}
.note{font:400 14px/1.35 var(--body);color:var(--muted);margin-top:12px}
"""
    picks = [('PhotoCraft', 'Photoshop-style editor in Rust', '82,269'), ('CleanYourTV', 'Debloats Android TV', '62,083'),
             ('Strata', 'Large models on your own PC', '49,374'), ('magpie', 'One pool for all your AI plans', '43,590'),
             ('Laya', 'Typed decisions for agents', '36,072')]
    lis = ''.join(f'<div class="li"><span><span class="n">{n}</span><span class="d">{d}</span></span><span class="s">{s}</span></div>' for n, d, s in picks)
    months = [('Sep', 2915), ('Oct', 3914), ('Nov', 4394)]
    bars = ''.join(f'<div class="bar"><em>{v:,}</em><i style="height:{v / 4394 * 150:.0f}px"></i></div>' for _, v in months)
    body = f'''<div class="mast"><span class="l">Fall 2026 edition</span><span class="t">{svg("github", 46, "var(--ink)")}Trending repos</span><span class="r">30 November 2026</span></div>
<div class="dbl" style="top:104px"></div>
<h1>11,223 new GitHub repos passed 100 stars this fall. I checked the top 300.</h1>
<div class="dbl" style="top:246px"></div>
<div class="cols">
 <div class="col box"><div class="kick">The season in numbers</div><b>11,223</b><span>new public repos with 100+ stars</span><b class="brick">103</b><span>of the top 300 failed my activity check</span><b>60</b><span>passed 10,000 stars</span></div>
 <div class="col"><div class="kick">Most-starred picks, stars on 30 Nov</div>{lis}</div>
 <div class="col"><div class="kick">New repos by month</div><div class="bars">{bars}</div><div class="bl">{"".join(f"<span>{m}</span>" for m, _ in months)}</div><div class="note">November leads, despite the least time to collect.</div></div>
</div>'''
    return page(fonts, css, body)

def render(name, html_text):
    out = os.path.join(HERE, 'out2'); os.makedirs(out, exist_ok=True)
    hp = os.path.join(out, name + '.html'); png = os.path.join(out, name + '@2x.png')
    open(hp, 'w', encoding='utf-8').write(html_text)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
                    '--window-size=1200,630', '--virtual-time-budget=8000', f'--screenshot={png}', 'file:///' + hp.replace('\\', '/')],
                   capture_output=True, timeout=120)
    im = Image.open(png).convert('RGB')
    im.resize((1200, 630), Image.LANCZOS).save(os.path.join(out, name + '.webp'), 'WEBP', quality=90)
    im.resize((800, 420), Image.LANCZOS).save(os.path.join(out, name + '-800w.webp'), 'WEBP', quality=86)
    print('rendered', name)

JOBS = {'claude-code-hooks': hooks, 'self-hosted-email-server': email, 'ai-code-review-tools': review, 'local-llm-for-coding': localllm, 'trending-github-repos': trending}
if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS): render(n, JOBS[n]())
