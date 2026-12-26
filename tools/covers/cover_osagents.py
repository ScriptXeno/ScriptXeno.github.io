# Cover for _posts/2026-12-28-best-open-source-ai-coding-agents.md: an accounting ledger page.
# Run from tools/covers: python cover_osagents.py  (writes out2/best-open-source-ai-coding-agents*.webp)
from covers import svg, page, render

def osagents():
    fonts = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display'
             '&family=IBM+Plex+Sans+Condensed:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=block">')
    css = """
:root{--paper:oklch(95% .022 95);--sheet:oklch(97.5% .012 100);--ink:oklch(20% .02 255);--muted:oklch(46% .02 250);
 --line:oklch(82% .035 230);--red:oklch(52% .17 25);
 --display:"Libre Caslon Display",Georgia,serif;--body:"IBM Plex Sans Condensed","Arial Narrow",sans-serif;--mono:"IBM Plex Mono",monospace}
body{color:var(--ink);font-family:var(--body)}
h1{position:absolute;left:54px;top:70px;width:500px;font:400 66px/1.08 var(--display);letter-spacing:-.01em;white-space:nowrap}
h1 span{display:block;color:var(--red)}
.sub{position:absolute;left:58px;top:250px;width:440px;font:400 22px/1.4 var(--body);color:var(--muted)}
.marks{position:absolute;left:58px;bottom:58px;display:flex;align-items:center;gap:22px}
.marks .t{font:500 17px var(--body);color:var(--muted);margin-left:6px}
.book{position:absolute;left:566px;top:40px;width:592px;height:550px;background:var(--sheet);border:1px solid var(--line);
 box-shadow:6px 6px 0 oklch(86% .02 95)}
.book::before{content:"";position:absolute;top:0;bottom:0;left:62px;border-left:2px solid var(--red)}
.book::after{content:"";position:absolute;top:0;bottom:0;left:66px;border-left:1px solid var(--red)}
.hd,.row{display:grid;grid-template-columns:62px 1fr 150px 150px;align-items:end;height:58px;border-bottom:1px solid var(--line)}
.hd{height:70px;border-bottom:3px double var(--red);font:500 16px var(--body);color:var(--muted)}
.hd span,.row span{padding:0 16px 12px;white-space:nowrap}
.n{font:400 15px var(--mono);color:var(--muted);text-align:right;padding-right:14px!important}
.a{font:600 25px var(--body)}
.l{font:400 17px var(--mono);color:var(--muted)}
.s{font:500 22px var(--mono);text-align:right}
.row.dead .a,.row.dead .l{text-decoration:line-through;text-decoration-thickness:2px;text-decoration-color:var(--red);color:var(--muted)}
.row.dead .s{font:500 17px var(--body);color:var(--red);text-align:right}
.foot{position:absolute;left:82px;right:16px;bottom:16px;font:400 15px var(--body);color:var(--muted)}
"""
    rows = [('OpenCode', 'MIT', '236,395'), ('Codex CLI', 'Apache-2.0', '140,075'), ('Pi', 'MIT', '129,722'),
            ('OpenHands', 'MIT', '96,388'), ('Cline', 'Apache-2.0', '72,357'), ('Goose', 'Apache-2.0', '58,239')]
    rs = ''.join(f'<div class="row"><span class="n">{i}</span><span class="a">{a}</span><span class="l">{l}</span><span class="s">{s}</span></div>'
                 for i, (a, l, s) in enumerate(rows, 1))
    rs += '<div class="row dead"><span class="n">7</span><span class="a">Roo Code</span><span class="l">Apache-2.0</span><span class="s">shut down 2026</span></div>'
    body = f"""<h1>The agent is free.<span>The model isn't.</span></h1>
<div class="sub">The open-source AI coding agents worth using, with licenses, local models and MCP support.</div>
<div class="marks">{svg("opencode", 30, "var(--ink)")}{svg("cline", 32, "var(--ink)")}{svg("qwen", 32, "var(--ink)")}{svg("ollama", 32, "var(--ink)")}{svg("claude", 30, "var(--ink)")}<span class="t">9 agents checked</span></div>
<div class="book"><div class="hd"><span></span><span>Agent</span><span>License</span><span style="text-align:right">GitHub stars</span></div>{rs}
<div class="foot">Stars pulled with gh api on December 26, 2026</div></div>"""
    return page(fonts, css, body)

if __name__ == '__main__':
    render('best-open-source-ai-coding-agents', osagents())
